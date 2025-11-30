#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试川小农聊天软件的回复功能
验证关键词匹配是否正常工作
"""

import json
import time
from scau_assistant import SCAUAssistant

# 创建川小农助手实例
assistant = SCAUAssistant()

# 测试问题列表，包含各种关键词
TEST_QUESTIONS = [
    # 基本信息
    "川农是211吗？",
    "四川农业大学的历史",
    "校训是什么？",
    # 校区信息
    "有几个校区？",
    "雅安校区在哪里？",
    "成都校区的地址",
    # 学院专业
    "有哪些学院？",
    "农学院有什么专业？",
    "动物科技学院的重点学科",
    # 校园生活
    "宿舍条件如何？",
    "学校食堂怎么样？",
    "图书馆开放时间",
    # 招生就业
    "录取分数线多少？",
    "就业率怎么样？",
    "考研情况如何？",
    # 通用对话
    "你好川小农",
    "你是谁？",
    "谢谢你",
    # 未匹配问题
    "今天天气怎么样？",
    "你知道人工智能吗？"
]

def test_local_responses():
    """测试本地SCAUAssistant类的回复功能"""
    print("="*60)
    print("测试川小农本地回复功能（关键词匹配）")
    print("="*60)
    
    for i, question in enumerate(TEST_QUESTIONS, 1):
        print(f"\n问题 {i}: {question}")
        response, _ = assistant.generate_response(question)
        print(f"回答: {response}")
        print("-" * 60)
        time.sleep(0.5)  # 稍微延迟，便于阅读
    
    print("\n本地测试完成！")
    print("如果所有问题都能得到适当的回答，说明关键词匹配功能正常工作。")
    print("\n提示：")
    print("1. 使用@川小农 问题 格式在聊天软件中提问")
    print("2. 可以尝试不同的关键词组合")
    print("3. 支持的关键词包括：校区、专业、宿舍、食堂、招生、就业等")

def print_usage_guide():
    """打印使用指南"""
    print("\n" + "="*60)
    print("川小农聊天助手使用指南")
    print("="*60)
    print("1. 在聊天软件中，使用@川小农 问题 格式提问")
    print("2. 支持的问题类型：")
    print("   - 学校基本信息（历史、简介、211、双一流等）")
    print("   - 校区信息（地址、位置、功能等）")
    print("   - 学院专业（学院设置、专业介绍、重点学科等）")
    print("   - 校园生活（宿舍、食堂、图书馆、活动等）")
    print("   - 招生就业（分数线、就业率、考研等）")
    print("   - 通用对话（问候、感谢等）")
    print("3. 示例：")
    print("   @川小农 学校有哪些校区？")
    print("   @川小农 宿舍条件怎么样？")
    print("   @川小农 你好")
    print("4. 其他功能：")
    print("   - @电影 视频链接 可以分享视频")
    print("="*60)

if __name__ == "__main__":
    # 运行本地测试
    test_local_responses()
    
    # 打印使用指南
    print_usage_guide()