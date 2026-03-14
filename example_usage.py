#!/usr/bin/env python3
"""
LLMUniversalFile API 使用示例
"""

import requests
import json

# API基础URL
BASE_URL = "http://localhost:5000/api"

def test_api():
    """测试API功能"""
    
    # 1. 测试健康检查
    print("=== 健康检查 ===")
    response = requests.get(f"{BASE_URL}/health")
    print(response.json())
    
    # 2. 创建文件
    print("\n=== 创建文件 ===")
    file_data = {
        "content": "这是一个测试文件内容。支持文本、表格、图片等多种格式。",
        "metadata": {
            "title": "测试文件",
            "author": "AI助手",
            "device_type": "desktop",
            "original_format": "text"
        }
    }
    
    response = requests.post(f"{BASE_URL}/create", json=file_data)
    result = response.json()
    file_id = result['file_id']
    print(f"文件创建成功，ID: {file_id}")
    
    # 3. 获取文件
    print("\n=== 获取文件 ===")
    response = requests.get(f"{BASE_URL}/{file_id}")
    print(response.json())
    
    # 4. 转换格式
    print("\n=== 转换格式 ===")
    formats = ['json', 'txt', 'md', 'csv']
    for fmt in formats:
        response = requests.get(f"{BASE_URL}/{file_id}/convert/{fmt}")
        result = response.json()
        print(f"{fmt.upper()} 格式:")
        print(result)
    
    # 5. 列出所有文件
    print("\n=== 列出所有文件 ===")
    response = requests.get(f"{BASE_URL}/files")
    print(response.json())

if __name__ == '__main__':
    print("LLMUniversalFile API 使用示例")
    print("请确保先运行 api_server.py")
    print("================================")
    test_api()