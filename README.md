# vless-decode

解码 iOS 端 Shadowrocket 导出的 VLESS 节点密文，并批量转换为适用于 Windows/Android 客户端的明文格式。  
Decode Base64-encoded VLESS nodes exported from Shadowrocket and convert them into plaintext format for cross-platform use.

---

## ✨ 功能 Features

- ✅ 解码 Shadowrocket 导出的 Base64 VLESS 节点  
  Decode Base64-encoded VLESS nodes exported from Shadowrocket  
- ✅ 输出标准 VLESS 明文格式（兼容 V2RayN/V2RayNG 等客户端）  
  Output standard plaintext format compatible with V2RayN / V2RayNG  
- ✅ 批量处理速度快  
  Fast batch processing  
- ✅ 纯 Python 实现，无额外依赖  
  Pure Python, no extra dependencies  
- ✅ 开源 MIT 许可证  
  MIT-licensed, free for personal/commercial use

---

## 📥 下载 Download

点击下方获取最新版本 Release：  
Download latest Release:

👉 **Releases**（发布版本）：  
https://github.com/baiz329/vless-decode/releases

---

## 🚀 使用方法 Usage

### ✅ 运行脚本 Run the script

```bash
python decode_vless.py input.txt output
````

参数说明 Parameters:

| 参数        | 说明                       | English              |
| --------- | ------------------------ | -------------------- |
| input.txt | 从 Shadowrocket 导出的节点文本文件 | Input node list file |
| output    | 输出目录（自动创建）               | Output directory     |

执行后生成三个文件：

| 文件名            | 说明              | English                  |
| -------------- | --------------- | ------------------------ |
| vmess_only.txt | 过滤出 VLESS 节点纯文本 | Cleaned plaintext nodes  |
| decoded.json   | 解密并解析后的 JSON 格式 | Parsed node JSON         |
| readable.txt   | 便于阅读的明文节点信息     | Human-friendly node list |

---

## 🔍 例子 Example

```bash
python decode_vless.py nodes.txt out
```

然后在 `out/` 文件夹中找到转换结果。

---

## 💡 支持平台 Platform

✅ Windows
✅ Linux
✅ macOS
✅ Python 3.7+

---

## 📄 授权 License

本项目基于 MIT 许可协议发布
Licensed under the MIT License

---

## 🙌 贡献 Contribute

欢迎提 Issue / PR 来帮助改进本工具！
Issues and Pull Requests are welcome!

---

## 👤 作者 Author

Baiz
GitHub: [https://github.com/baiz329](https://github.com/baiz329)
