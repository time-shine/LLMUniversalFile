#!/usr/bin/env python3
"""
LLMUniversalFile Flask API Server
通用文件格式API服务器 - 提供文件格式转换和处理服务
"""

import json
import os
from flask import Flask, request, jsonify
from datetime import datetime
import uuid

app = Flask(__name__)

class LLMUniversalFile:
    """通用文件格式处理类"""
    
    @staticmethod
    def create_universal_file(content, metadata=None):
        """创建通用文件格式"""
        if metadata is None:
            metadata = {}
        
        # 标准化元数据
        default_metadata = {
            "format_version": "1.0",
            "title": metadata.get("title", "Untitled"),
            "author": metadata.get("author", ""),
            "create_time": datetime.now().isoformat(),
            "device_type": metadata.get("device_type", "unknown"),
            "original_format": metadata.get("original_format", "text")
        }
        
        # 标准化内容
        if isinstance(content, str):
            default_content = {
                "text": content,
                "markdown": content,
                "table": [],
                "data": {},
                "binary_refs": []
            }
        elif isinstance(content, dict):
            default_content = content
        else:
            default_content = {
                "text": str(content),
                "markdown": str(content),
                "table": [],
                "data": {},
                "binary_refs": []
            }
        
        universal_file = {
            "format_version": default_metadata["format_version"],
            "metadata": default_metadata,
            "content": default_content,
            "export_mapping": {
                "txt": "$.content.text",
                "md": "$.content.markdown",
                "csv": "$.content.table",
                "bin": "$.content.binary_refs"
            }
        }
        
        return universal_file
    
    @staticmethod
    def convert_to_format(universal_file, target_format):
        """转换为指定格式"""
        content = universal_file.get("content", {})
        mapping = universal_file.get("export_mapping", {})
        
        if target_format == "json":
            return universal_file
        elif target_format == "txt":
            return content.get("text", "")
        elif target_format == "md":
            return content.get("markdown", "")
        elif target_format == "csv":
            # 简单的CSV转换
            table_data = content.get("table", [])
            if table_data:
                lines = [",".join(map(str, row)) for row in table_data]
                return "\n".join(lines)
            return ""
        else:
            return {"error": f"Unsupported format: {target_format}"}

# 存储已创建的文件（实际应用中应使用数据库）
file_storage = {}

@app.route('/api/create', methods=['POST'])
def create_file():
    """创建通用文件"""
    try:
        data = request.get_json()
        content = data.get('content', '')
        metadata = data.get('metadata', {})
        
        # 创建通用文件
        universal_file = LLMUniversalFile.create_universal_file(content, metadata)
        
        # 生成文件ID
        file_id = str(uuid.uuid4())
        file_storage[file_id] = universal_file
        
        return jsonify({
            'success': True,
            'file_id': file_id,
            'file': universal_file
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/<file_id>', methods=['GET'])
def get_file(file_id):
    """获取文件"""
    if file_id in file_storage:
        return jsonify({
            'success': True,
            'file': file_storage[file_id]
        })
    else:
        return jsonify({
            'success': False,
            'error': 'File not found'
        }), 404

@app.route('/api/<file_id>/convert/<format_type>', methods=['GET'])
def convert_file(file_id, format_type):
    """转换文件格式"""
    if file_id not in file_storage:
        return jsonify({
            'success': False,
            'error': 'File not found'
        }), 404
    
    try:
        universal_file = file_storage[file_id]
        converted = LLMUniversalFile.convert_to_format(universal_file, format_type)
        
        return jsonify({
            'success': True,
            'format': format_type,
            'data': converted
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/api/files', methods=['GET'])
def list_files():
    """列出所有文件"""
    return jsonify({
        'success': True,
        'files': list(file_storage.keys())
    })

@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查"""
    return jsonify({
        'status': 'healthy',
        'service': 'LLMUniversalFile API',
        'version': '1.0.0'
    })

if __name__ == '__main__':
    # 创建必要的目录
    os.makedirs('data', exist_ok=True)
    
    # 启动服务器
    app.run(debug=True, host='0.0.0.0', port=5000)