# UniMemory AI

浏览器端本地文件记忆工具。读取文件夹 → 构建大学四年时间线 → AI 生成毕业回忆。

---

## 快速开始

### 1. 启动

```bash
python server.py
```

浏览器打开 `http://localhost:8081`。

### 2. 获取 API Key

回忆生成和问答功能需要 DeepSeek API：

1. 打开 [platform.deepseek.com](https://platform.deepseek.com) 注册
2. 创建 API Key，复制 `sk-xxx...`
3. 在页面设置面板中填入 Key，点击保存

（新用户免费送 500 万 token）

### 3. 使用

选文件夹 → 查看时间线 → 填写个人信息（可选） → 生成大学回忆

---

## 文件说明

| 文件 | 作用 |
|------|------|
| `index.html` | 完整应用 |
| `server.py` | 本地服务器（端口 8081） |
| `start.bat` | Windows 一键启动 |
