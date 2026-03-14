# UniFile: 通用文件格式（LLM 友好 + 全设备兼容）

## 🔥 核心目标
设计一套单一文件格式，同时满足：
- 📱 兼容所有设备（相机/工控/监控/手机/3D打印机/嵌入式）
- 🤖 对大语言模型（LLM）极度友好（易解析、易生成、易转换）
- 📊 无损映射到所有通用格式（TXT/JSON/CSV/PDF/MD/BIN/HEX 等）

## 📋 格式规范
### 核心结构（UTF-8 纯文本 + JSON-LD）
```json
{
  "format_version": "1.0",
  "metadata": {
    "title": "",
    "author": "",
    "create_time": "",
    "device_type": "",  // 标记设备类型：camera/industrial/mobile/3dprinter 等
    "original_format": ""
  },
  "content": {
    "text": "纯文本内容（LLM 直接读取）",
    "markdown": "兼容文档渲染",
    "table": [["列1","列2"],[1,2]],  // 兼容 CSV/Excel
    "data": {},                      // 任意结构化数据
    "binary_refs": [                 // 嵌入图片/固件等二进制数据
      {
        "type": "image/jpeg",
        "encoding": "base64",
        "data": "..."
      }
    ]
  },
  "export_mapping": {  // 一键导出为任意格式
    "txt": "$.content.text",
    "md": "$.content.markdown",
    "csv": "$.content.table",
    "bin": "$.content.binary_refs"
  }
}
