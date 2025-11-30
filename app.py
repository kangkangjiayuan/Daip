from flask import Flask, render_template, request, jsonify, redirect
from flask_socketio import SocketIO, emit, join_room, leave_room
import json
import os
from datetime import datetime
# 导入川小农助手类
from scau_assistant import SCAUAssistant
# 导入腾讯视频爬虫模块
from tencent_video_crawler import TencentVideoCrawler

# 初始化视频爬虫
video_crawler = TencentVideoCrawler(
    output_format='json',
    max_retries=3,
    max_workers=5
)

# 创建川小农助手实例
assistant = SCAUAssistant()

app = Flask(__name__)
app.config['SECRET_KEY'] = 'daipp_secret_key'
socketio = SocketIO(app, cors_allowed_origins="*")

# 存储在线用户信息
online_users = {}
# 默认房间名
DEFAULT_ROOM = 'chat_room'

# 读取配置文件
def load_config():
    config_path = 'config.json'
    if os.path.exists(config_path):
        with open(config_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    return {'servers': []}

# 主页路由（登录页）
@app.route('/')
def login():
    config = load_config()
    return render_template('login.html', servers=config['servers'])

# 聊天室路由
@app.route('/chat')
def chat():
    nickname = request.args.get('nickname')
    if not nickname:
        return redirect('/')
    return render_template('chat.html', nickname=nickname)

# 检查昵称是否已存在
@app.route('/check_nickname', methods=['POST'])
def check_nickname():
    nickname = request.json.get('nickname')
    return jsonify({'available': nickname not in online_users})

# Socket.IO 事件处理
@socketio.on('connect')
def handle_connect():
    print('Client connected')

@socketio.on('disconnect')
def handle_disconnect():
    # 查找断开连接的用户
    disconnected_user = None
    for nickname, sid in online_users.items():
        if sid == request.sid:
            disconnected_user = nickname
            break
    
    if disconnected_user:
        del online_users[disconnected_user]
        # 通知房间内其他用户
        emit('user_left', {
            'nickname': disconnected_user,
            'online_users': list(online_users.keys())
        }, room=DEFAULT_ROOM, broadcast=True)
        leave_room(DEFAULT_ROOM)

@socketio.on('join_room')
def handle_join_room(data):
    nickname = data['nickname']
    online_users[nickname] = request.sid
    join_room(DEFAULT_ROOM)
    
    # 发送欢迎消息
    emit('welcome', {
        'message': f'{nickname} 加入了聊天室！',
        'online_users': list(online_users.keys())
    }, room=DEFAULT_ROOM, broadcast=True)

@socketio.on('send_message')
def handle_send_message(data):
    nickname = data['nickname']
    message = data['message']
    
    # 检查是否为@命令
    if message.startswith('@'):
        # 简单处理@命令
        if '@川小农' in message:
            # 提取用户问题
            question = message.split('@川小农', 1)[1].strip() if len(message.split('@川小农', 1)) > 1 else ''
            
            # 先发送用户的原始消息，让提问显示出来
            emit('new_message', {
                'nickname': nickname,
                'message': message,
                'is_at': True
            }, room=DEFAULT_ROOM, broadcast=True)
            
            # AI回复逻辑
            ai_message = generate_ai_response(question)
            
            # 再发送AI的回复
            emit('new_message', {
                'nickname': '川小农',
                'message': ai_message,
                'is_ai': True,
                'is_at': True
            }, room=DEFAULT_ROOM, broadcast=True)
        elif '@电影' in message:
            # 提取消息内容
            message_content = message.split('@电影', 1)[1].strip()
            
            # 检查是否有URL参数
            import re
            url_match = re.search(r'https?://[\w\-\._~:/?#[\]@!\$&\'\(\)\*\+,;=.]+', message_content)
            
            if url_match:
                url = url_match.group(0)
                # 判断是否是腾讯视频链接
                if 'v.qq.com' in url or 'video.qq.com' in url:
                    # 从腾讯视频URL中提取视频ID
                    video_id_match = re.search(r'/([a-zA-Z0-9]+)\.html', url)
                    if video_id_match:
                        video_id = video_id_match.group(1)
                        # 清理video_id，移除可能的特殊字符
                        clean_video_id = re.sub(r'[^a-zA-Z0-9]', '', video_id)
                        # 构建腾讯视频原始URL
                        original_url = f"https://v.qq.com/x/cover/{clean_video_id}.html"
                        # 使用指定的解析服务URL
                        embed_url = f"https://jx.m3u8.tv/jiexi/?url={original_url}"
                        emit('new_message', {
                            'nickname': nickname,
                            'message': '分享了一个腾讯视频：',
                            'is_movie': True,
                            'movie_url': embed_url
                        }, room=DEFAULT_ROOM, broadcast=True)
                    else:
                        # 无法提取视频ID
                        emit('new_message', {
                            'nickname': nickname,
                            'message': '无法从链接中提取视频ID',
                            'is_movie': False
                        }, room=DEFAULT_ROOM, broadcast=True)
                else:
                    # 非腾讯视频URL，使用解析服务URL
                    embed_url = f"https://jx.m3u8.tv/jiexi/?url={url}"
                    emit('new_message', {
                        'nickname': nickname,
                        'message': f'分享了一个视频链接：{url}',
                        'is_movie': True,
                        'movie_url': embed_url
                    }, room=DEFAULT_ROOM, broadcast=True)
            else:
                # 用户没有提供URL，自动获取一个随机免费电影
                emit('new_message', {
                    'nickname': nickname,
                    'message': '正在为您查找免费电影...',
                    'is_movie': False
                }, room=DEFAULT_ROOM, broadcast=True)
                
                # 获取随机免费电影
                try:
                    random_video = video_crawler.get_random_free_video()
                    if random_video:
                        # 获取视频ID，兼容新旧格式
                        video_id = random_video.get('video_id', random_video.get('id', ''))
                        embed_url = video_crawler.get_iframe_url(video_id)
                        video_info = f"为您找到免费电影《{random_video['title']}》\n"
                        if random_video.get('duration') and random_video['duration'] != '未知时长':
                            video_info += f"时长：{random_video['duration']}\n"
                        if random_video.get('description') and random_video['description'] != '暂无简介':
                            video_info += f"简介：{random_video['description'][:200]}..."
                        
                        # 如果有播放链接，添加到消息中
                        play_url = random_video.get('url', random_video.get('play_url', ''))
                        if play_url:
                            video_info += f"\n播放链接：{play_url}"
                        
                        emit('new_message', {
                            'nickname': '川小农',
                            'message': video_info,
                            'is_movie': True,
                            'movie_url': embed_url,
                            'is_ai': True
                        }, room=DEFAULT_ROOM, broadcast=True)
                    else:
                        emit('new_message', {
                            'nickname': '川小农',
                            'message': '暂时无法获取免费电影资源，请稍后再试',
                            'is_ai': True
                        }, room=DEFAULT_ROOM, broadcast=True)
                except Exception as e:
                    print(f"获取随机电影失败: {str(e)}")
                    emit('new_message', {
                        'nickname': '川小农',
                        'message': '获取电影信息时出错，请稍后重试',
                        'is_ai': True
                    }, room=DEFAULT_ROOM, broadcast=True)
        else:
            # 普通@提醒
            emit('new_message', {
                'nickname': nickname,
                'message': message,
                'is_at': True
            }, room=DEFAULT_ROOM, broadcast=True)
    else:
        # 普通消息
        emit('new_message', {
            'nickname': nickname,
            'message': message
        }, room=DEFAULT_ROOM, broadcast=True)

# 退出聊天室
@socketio.on('leave_room')
def handle_leave_room(data):
    nickname = data['nickname']
    if nickname in online_users:
        del online_users[nickname]
        leave_room(DEFAULT_ROOM)
        emit('user_left', {
            'nickname': nickname,
            'online_users': list(online_users.keys())
        }, room=DEFAULT_ROOM, broadcast=True)

# AI回复生成函数 - 使用川小农助手类提供完整的关键词匹配功能
def generate_ai_response(question):
    """
    使用SCAUAssistant类生成AI回复
    参数:
        question: 用户问题
    返回:
        生成的回复文本
    """
    try:
        # 确保问题不为None
        if question is None:
            question = ""
        
        # 去除首尾空格
        question = question.strip()
        
        # 如果问题为空，返回引导用户提问的消息
        if not question:
            return "你好！我是川小农，四川农业大学的AI百科助手。请问你想了解关于川农的哪些信息呢？比如：学校历史、校区、专业设置、宿舍环境等。"
        
        # 调用川小农助手类的generate_response方法
        response, _ = assistant.generate_response(question)
        
        # 确保返回的回复不为空
        if not response or response.strip() == "":
            return f"感谢你的提问：'{question}'。请尝试使用更具体的关键词，如'校区'、'专业'、'宿舍'、'招生'等，我会为你提供详细解答！"
        
        return response
    except Exception as e:
        print(f"生成AI回复时出错: {str(e)}")
        return f"很抱歉，在处理你的问题'{question}'时遇到了一些困难。请稍后再试，或者尝试使用不同的关键词提问。"


if __name__ == '__main__':
    socketio.run(app, host='0.0.0.0', port=5000, debug=True)