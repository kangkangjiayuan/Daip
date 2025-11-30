#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
四川农业大学百科小助手 - 川小农
功能：回答关于四川农业大学的各类问题
作者：AI助手
"""

import os
import sys
import time
from datetime import datetime

class SCAUAssistant:
    """四川农业大学百科小助手类"""
    
    def __init__(self):
        """初始化川小农，加载知识库"""
        # 加载四川农业大学知识库
        self.knowledge_base = self._load_knowledge_base()
        self.general_responses = self._load_general_responses()
        self.welcome_message = "欢迎使用川小农四川农业大学百科小助手！\n"
        self.welcome_message += "在这里你可以了解关于四川农业大学的各类信息。\n"
        self.welcome_message += "你可以问我关于学校基本信息、校区介绍、专业设置、招生政策等问题。\n"
        self.welcome_message += "输入 '帮助' 查看使用指南，输入 '退出' 结束对话。\n"
        self.welcome_message += "=" * 60
    
    def _load_knowledge_base(self):
        """加载四川农业大学详细知识库 - 按类别组织，支持关键词匹配"""
        return {
            # 基本信息
            '基本信息': {
                'keywords': ['川农', '四川农业大学', '学校', '简介', '概况', '211', '双一流'],
                'response': '四川农业大学（简称川农）是一所以生物科技为特色，农业科技为优势，多学科协调发展的国家"双一流"建设高校，国家"211工程"重点建设大学。'
            },
            '建校历史': {
                'keywords': ['始建', '建校', '历史', '前身', '哪一年', '什么时候', '发展历程', '1906', '通省农业学堂'],
                'response': '四川农业大学始建于1906年，前身是四川通省农业学堂。历经国立四川大学农学院、四川农学院等时期，1985年更名为四川农业大学，2005年成为国家"211工程"重点建设高校，2017年入选国家"双一流"建设高校。'
            },
            '校训': {
                'keywords': ['校训', '精神', '理念', '追求真理', '造福社会', '自强不息'],
                'response': '四川农业大学的校训是"追求真理、造福社会、自强不息"，体现了学校的办学理念和精神追求。'
            },
            
            # 校区信息
            '校区': {
                'keywords': ['校区', '几个校区', '校区地址', '位置', '主校区', '三个校区'],
                'response': '四川农业大学有三个校区：雅安校区（主校区）、成都校区（温江）和都江堰校区。各校区功能定位明确，学科布局合理。'
            },
            '雅安校区': {
                'keywords': ['雅安', '雅安校区', '本部', '雨城', '新康路'],
                'response': '雅安校区是四川农业大学的主校区，位于四川省雅安市雨城区新康路46号，主要集中了部分学院和科研机构，环境优美，底蕴深厚。'
            },
            '成都校区': {
                'keywords': ['成都', '成都校区', '温江', '惠民路'],
                'response': '成都校区位于成都市温江区惠民路211号，是学校近年来重点发展的校区，拥有完善的教学科研设施和现代化的校园环境。'
            },
            '都江堰校区': {
                'keywords': ['都江堰', '都江堰校区', '建设路'],
                'response': '都江堰校区位于都江堰市建设路288号，以旅游、水利、建筑等相关学科为主，依托世界文化遗产都江堰的地理优势。'
            },
            
            # 学院专业
            '学院': {
                'keywords': ['学院', '有哪些学院', '学院设置', '院系', '26个学院'],
                'response': '四川农业大学设有26个学院，涵盖农学、工学、理学、经济学、管理学、文学、法学、教育学、艺术学等9大学科门类。'
            },
            '农学院': {
                'keywords': ['农学院', '农业学院', '作物学', '农学专业'],
                'response': '农学院是四川农业大学历史最悠久的学院之一，拥有作物学一级学科国家重点学科，主要专业包括农学、植物保护、种子科学与工程等。'
            },
            '动物科技学院': {
                'keywords': ['动物科技学院', '动科院', '动物科学', '畜牧学', '草业科学'],
                'response': '动物科技学院拥有畜牧学一级学科国家重点学科，主要专业包括动物科学、草业科学、水产养殖学等。'
            },
            '动物医学院': {
                'keywords': ['动物医学院', '动医院', '动物医学', '兽医学', '动植物检疫'],
                'response': '动物医学院拥有兽医学一级学科国家重点学科，主要专业包括动物医学、动植物检疫等。'
            },
            '专业': {
                'keywords': ['专业', '有哪些专业', '专业设置', '学科', '91个专业', '特色专业'],
                'response': '四川农业大学设有91个本科专业，涵盖9大学科门类，其中农学、动物科学、动物医学、林学、园艺、农业资源与环境等是国家级特色专业。'
            },
            '重点学科': {
                'keywords': ['重点学科', '优势学科', '国家重点', '一流学科', '一级学科', '作物学', '畜牧学', '兽医学'],
                'response': '四川农业大学拥有作物学、畜牧学、兽医学、林学、生物学5个一级学科国家重点学科（培育），以及作物遗传育种、动物营养与饲料科学、预防兽医学3个二级学科国家重点学科。'
            },
            
            # 校园生活
            '宿舍': {
                'keywords': ['宿舍', '住宿', '寝室', '住', '空调', '卫生间', '4人间', '6人间'],
                'response': '川农的宿舍条件良好，大部分为4人间或6人间，配备空调、独立卫生间、热水、网络等设施，雅安校区和成都校区的宿舍环境有所不同。'
            },
            '食堂': {
                'keywords': ['食堂', '吃饭', '餐厅', '饮食', '杏苑', '桂苑', '稻香苑', '清真食堂'],
                'response': '学校各校区都有多个食堂，雅安校区有杏苑、桂苑、槐苑等食堂；成都校区有稻香苑、清真食堂等；都江堰校区有李苑等食堂，提供丰富多样的菜品。'
            },
            '图书馆': {
                'keywords': ['图书馆', '图书', '借阅', '看书', '藏书', '电子资源'],
                'response': '四川农业大学图书馆藏书丰富，拥有纸质图书300余万册，电子图书300余万册，数字资源平台多个，为师生提供良好的学习和研究环境。'
            },
            '校园活动': {
                'keywords': ['活动', '社团', '校园活动', '学生会', '晚会', '运动会', '科技文化节'],
                'response': '学校有百余个学生社团，校园活动丰富多彩，包括迎新晚会、运动会、科技文化节、社团文化节、学术讲座等，为学生提供了展示才华和交流的平台。'
            },
            
            # 招生就业
            '招生': {
                'keywords': ['招生', '报考', '志愿', '录取', '招生计划', '招生简章'],
                'response': '四川农业大学每年面向全国招生，招生计划涵盖普通本科、艺术本科、国家专项计划、地方专项计划等多个类型。'
            },
            '录取分数': {
                'keywords': ['分数', '分数线', '录取分数', '多少分', '最低分', '平均分'],
                'response': '川农的录取分数线因省份、专业、年份等因素而异，建议考生参考学校招生网站发布的历年录取分数情况。'
            },
            '就业': {
                'keywords': ['就业', '工作', '前景', '就业率', '就业方向', '就业情况', '90%'],
                'response': '川农毕业生就业率一直保持在90%以上，受到用人单位的广泛认可，就业领域涵盖农业、食品、生物、教育、管理等多个行业。'
            },
            '考研': {
                'keywords': ['考研', '研究生', '升学', '读研', '博士', '硕士', '学位授权'],
                'response': '川农有完善的研究生培养体系，拥有博士学位授权一级学科11个，硕士学位授权一级学科20个，每年有大量学生成功考取本校或国内外知名高校的研究生。'
            },
            
            # 联系方式
            '联系电话': {
                'keywords': ['电话', '联系电话', '联系方式', '咨询电话', '028', '0835', '86290999', '2882501'],
                'response': '学校招生就业处联系电话：028-86290999（成都校区）、0835-2882501（雅安校区）。'
            },
            '地址': {
                'keywords': ['地址', '在哪里', '位置', '新康路46号', '惠民路211号', '建设路288号'],
                'response': '雅安校区地址：四川省雅安市雨城区新康路46号；成都校区地址：四川省成都市温江区惠民路211号；都江堰校区地址：四川省都江堰市建设路288号。'
            }
        }
    
    def _load_general_responses(self):
        """加载通用预设问答 - 支持关键词匹配"""
        return {
            '你好': {
                'keywords': ['你好', '嗨', '嘿', '哈喽', '早上好', '晚上好', '中午好'],
                'response': '你好！我是川小农，四川农业大学的AI百科助手，很高兴为你服务！请问你想了解关于川农的哪些信息呢？'
            },
            '你是谁': {
                'keywords': ['你是谁', '什么是', '你叫什么', '身份', '谁是'],
                'response': '我是川小农，四川农业大学的智能百科助手，专门为你提供关于川农的各类详细信息和解答相关问题。'
            },
            '你能做什么': {
                'keywords': ['你能做什么', '功能', '帮助', '怎么用', '使用指南'],
                'response': '我是川农百科小助理，可以为你提供四川农业大学的详细信息，包括学校历史、学科专业、校园生活、招生就业等方面的问题。你有什么想了解的吗？'
            },
            '谢谢': {
                'keywords': ['谢谢', '感谢', '谢谢啦', '多谢', '感谢你'],
                'response': '不客气！能帮到你我很开心！如果还有其他关于川农的问题，随时可以问我。'
            },
            '再见': {
                'keywords': ['再见', '拜拜', '下次见', '拜拜啦', '再见了'],
                'response': '再见！祝你学习进步，生活愉快！如果以后有关于川农的问题，欢迎随时咨询我！'
            },
            '帮助': {
                'keywords': ['帮助', '指南', '使用', '怎么用', '说明'],
                'response': '你可以问我关于四川农业大学的各种问题，比如：\n- 学校基本信息（历史、校区、重点学科等）\n- 学院和专业设置\n- 校园生活（宿舍、食堂、图书馆等）\n- 学习相关（考研、就业、科研等）\n- 招生与报考信息\n- 校园文化和知名校友等\n输入"退出"或"exit"结束对话。'
            },
            '时间': {
                'keywords': ['时间', '现在几点', '几点了', '时刻'],
                'response': f'现在是{datetime.now().strftime("%H:%M:%S")}。'
            },
            '日期': {
                'keywords': ['日期', '今天几号', '几号', '年月日'],
                'response': f'今天是{datetime.now().strftime("%Y年%m月%d日")}。'
            }
        }
    
    def generate_response(self, question):
        """
        根据用户问题生成回答（优化版，支持更灵活的关键词匹配）
        参数:
            question: 用户输入的问题
        返回:
            response: 生成的回答
            should_exit: 是否应该退出
        """
        try:
            # 确保问题不为空
            if not question:
                return "你好！我是川小农，四川农业大学的AI百科助手。请告诉我你想了解关于川农的什么信息？", False
            
            # 将问题转换为小写以提高匹配成功率
            question_lower = question.lower()
            
            # 检查是否是退出命令
            if any(cmd in question_lower for cmd in ['退出', 'exit', 'quit', 'q', 'bye', '再见']):
                return '退出', True
            
            # 1. 优化的关键词匹配 - 先检查通用问题
            # 允许用户输入中包含额外字符，只要包含关键词即可
            for intent, data in self.general_responses.items():
                for keyword in data['keywords']:
                    if keyword in question_lower:
                        return data['response'], False
            
            # 2. 优化的关键词匹配 - 川农相关知识
            # 优先匹配更具体的关键词
            matched_responses = []
            for category, data in self.knowledge_base.items():
                for keyword in data['keywords']:
                    if keyword in question_lower:
                        # 根据关键词长度和匹配位置给予不同权重
                        # 关键词越长，匹配越精确，优先级越高
                        weight = len(keyword)
                        matched_responses.append((weight, data['response']))
            
            # 如果有匹配结果，返回权重最高的（关键词最长的）
            if matched_responses:
                # 按权重降序排序
                matched_responses.sort(reverse=True, key=lambda x: x[0])
                return matched_responses[0][1], False
            
            # 3. 如果没有精确匹配，尝试模糊匹配
            # 对于包含多个关键词的问题，寻找最相关的类别
            for category, data in self.knowledge_base.items():
                # 计算匹配的关键词数量
                matched_count = sum(1 for keyword in data['keywords'] if keyword in question_lower)
                if matched_count > 0:
                    return data['response'], False
            
            # 4. 如果没有匹配到关键词，返回默认回复
            return f'感谢你的提问！作为川农百科小助理，我可以回答关于四川农业大学的各种问题，比如：\n- 基本信息：川农、学校简介、历史、校训\n- 校区：雅安校区、成都校区、都江堰校区\n- 专业：学院设置、重点学科、特色专业\n- 生活：宿舍、食堂、图书馆\n- 招生：录取分数、就业情况、考研\n请尝试使用以上关键词提问！', False
        except Exception as e:
            print(f"生成回复时出错: {str(e)}")
            return "抱歉，我在处理你的问题时遇到了困难。请尝试使用简单的关键词提问，如'校区'、'专业'、'宿舍'等。", False
    
    def print_with_delay(self, text, delay=0.02):
        """模拟打字效果输出文本"""
        result = []
        for char in text:
            result.append(char)
            # 每累积一段就输出一次，避免重复显示
            if len(result) % 50 == 0:
                print(''.join(result), end='', flush=True)
                result = []
            time.sleep(delay)
        # 输出剩余部分
        if result:
            print(''.join(result), flush=True)
        print()
    
    def run(self):
        """启动川小农交互界面"""
        # 清屏
        os.system('cls' if os.name == 'nt' else 'clear')
        
        # 打印欢迎信息
        self.print_with_delay(self.welcome_message, delay=0.01)
        print()
        
        while True:
            try:
                # 获取用户输入
                print("\033[34m" + "你: " + "\033[0m", end="")
                question = input().strip()
                
                # 生成回复
                response, should_exit = self.generate_response(question)
                
                # 检查是否退出
                if should_exit:
                    print("\033[32m" + "川小农: " + "\033[0m", end="")
                    self.print_with_delay("谢谢你的使用！再见！", delay=0.02)
                    break
                
                # 输出回复
                print("\033[32m" + "川小农: " + "\033[0m", end="")
                self.print_with_delay(response, delay=0.02)
                print("-" * 60)
                
            except KeyboardInterrupt:
                print("\n\033[32m" + "川小农: " + "\033[0m", end="")
                self.print_with_delay("程序被中断，再见！", delay=0.02)
                break
            except Exception as e:
                print("\n\033[31m" + "错误: " + "\033[0m" + str(e))
                print("-" * 60)

if __name__ == "__main__":
    try:
        assistant = SCAUAssistant()
        assistant.run()
    except Exception as e:
        print(f"程序运行出错: {e}")
        sys.exit(1)