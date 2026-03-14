# LLMUniversalFile API 服务器

## 概述
这是一个基于Flask的API服务器，用于处理LLMUniversalFile通用文件格式。

## 快速开始

### 1. 安装依赖
```bash
pip install -r requirements.txt
```

### 2. 启动服务器
```bash
python api_server.py
```

服务器将在 `http://localhost:5000` 启动。

### 3. 运行示例
```bash
python example_usage.py
```

## API 端点

### 健康检查
```
GET /api/health
```
返回服务器健康状态。

### 创建文件
```
POST /api/create
Content-Type: application/json

{
    "content": "文件内容",
    "metadata": {
        "title": "文件标题",
        "author": "作者",
        "device_type": "设备类型",
        "original_format": "原始格式"
    }
}
```

### 获取文件
```
GET /api/{file_id}
```

### 转换文件格式
```
GET /api/{file_id}/convert/{format_type}
```
支持的格式：`json`, `txt`, `md`, `csv`

### 列出所有文件
```
GET /api/files
```

## 使用示例

### Python示例
```python
import requests

# 创建文件
response = requests.post('http://localhost:5000/api/create', json={
    "content": "测试内容",
    "metadata": {
        "title": "我的文件",
        "author": "开发者"
    }
})
file_id = response.json()['file_id']

# 转换为Markdown
response = requests.get(f'http://localhost:5000/api/{file_id}/convert/md')
markdown_content = response.json()['data']
```

### curl示例
```bash
# 创建文件
curl -X POST http://localhost:5000/api/create \
  -H "Content-Type: application/json" \
  -d '{"content": "Hello World", "metadata": {"title": "测试文件"}}'

# 转换为文本格式
curl http://localhost:5000/api/{file_id}/convert/txt
```

## 文件格式说明

LLMUniversalFile采用JSON格式，包含以下结构：

```json
{
  "format_version": "1.0",
  "metadata": {
    "title": "",
    "author": "",
    "create_time": "",
    "device_type": "",
    "original_format": ""
  },
  "content": {
    "text": "纯文本内容",
    "markdown": "Markdown内容",
    "table": [["表头"], ["数据"]],
    "data": {},
    "binary_refs": []
  },
  "export_mapping": {
    "txt": "$.content.text",
    "md": "$.content.markdown",
    "csv": "$.content.table",
    "bin": "$.content.binary_refs"
  }
}
```

## 部署说明

### 开发环境
```bash
python api_server.py
```

### 生产环境
建议使用Gunicorn：
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 api_server:app
```

## 注意事项

1. 当前实现使用内存存储，重启服务器会丢失数据
2. 生产环境建议使用数据库持久化存储
3. 需要添加身份验证和授权机制
4. 支持的二进制数据类型需要进一步扩展