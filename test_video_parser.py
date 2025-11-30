#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
腾讯视频URL解析测试脚本
功能：验证视频URL到iframe格式的转换是否正确
作者：AI助手
"""

import re

def parse_tencent_video_url(url):
    """
    解析腾讯视频URL，提取视频ID并生成iframe嵌入链接
    
    Args:
        url: 腾讯视频原始URL
        
    Returns:
        可嵌入的iframe URL，如果解析失败返回None
    """
    if 'v.qq.com' in url:
        # 从腾讯视频URL中提取视频ID
        video_id_match = re.search(r'/([a-zA-Z0-9]+)\.html', url)
        if video_id_match:
            video_id = video_id_match.group(1)
            # 构建可嵌入的iframe URL
            embed_url = f'https://v.qq.com/iframe/player.html?vid={video_id}&tiny=0&auto=0'
            return embed_url
    return None

def test_video_parser():
    """测试视频URL解析功能"""
    print("开始测试腾讯视频URL解析功能...\n")
    
    # 测试用例 - 各种腾讯视频URL格式
    test_cases = [
        # 用户提供的URL
        "https://v.qq.com/x/cover/mzc00200d70bilg/g4101f350j1.html",
        
        # 其他可能的腾讯视频URL格式
        "https://v.qq.com/x/page/a1352p89j9c.html",
        "https://v.qq.com/x/cover/y873p2x6j2u.html?vid=s0031z7y0z2",
        "https://v.qq.com/x/cover/y873p2x6j2u/s0031z7y0z2.html",
        "https://v.qq.com/detail/m/mzc00200d70bilg.html",
        
        # 非腾讯视频URL（应该返回None）
        "https://www.bilibili.com/video/BV1xx411c7mC",
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    ]
    
    # 执行测试
    for i, url in enumerate(test_cases, 1):
        print(f"测试用例 {i}: {url}")
        embed_url = parse_tencent_video_url(url)
        
        if embed_url:
            print(f"✅ 成功解析！")
            print(f"视频ID: {embed_url.split('vid=')[1].split('&')[0]}")
            print(f"嵌入URL: {embed_url}")
        else:
            print(f"❌ 解析失败，非腾讯视频URL或格式不支持")
        print("-" * 60)
    
    print("\n测试完成！")
    print("提示：在聊天中使用 '@电影 https://v.qq.com/x/cover/mzc00200d70bilg/g4101f350j1.html' 可以分享并播放此视频")

if __name__ == "__main__":
    test_video_parser()