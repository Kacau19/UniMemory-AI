<p align="center">
  <h1 align="center">🧠 UniMemory AI</h1>
  <p align="center"><strong>你的大学四年，值得被写成故事。</strong></p>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License">
  <img src="https://img.shields.io/badge/python-3.x-green" alt="Python">
  <img src="https://img.shields.io/badge/browser-Chrome%20%7C%20Edge%20%7C%20Safari-lightgrey" alt="Browser">
  <img src="https://img.shields.io/badge/AI-DeepSeek%20%7C%20OpenAI-purple" alt="AI">
</p>

---

UniMemory AI 是一款**浏览器端本地文件记忆工具**。选择一个文件夹，它会自动扫描、分类、聚类，构建大学四年时间线，并通过 AI 生成一份专属于你的毕业回忆录。

> 不是文件管理器。不是数据分析工具。是一个**把数字足迹还原成人生故事的 AI 产品**。

---

## ✨ 核心功能

| 模块 | 说明 |
|------|------|
| 📁 **智能扫描** | 递归遍历文件夹，支持 20,000+ 文件，实时进度，噪音自动过滤 |
| 📊 **文件分析** | 8 大主题自动归类（课程/项目/竞赛/实习/留学/论文/社团/其他） |
| ⏳ **时间线视图** | 按学年卡片展示，统计栏 + 时间轴 + AI 学年叙事 |
| 🤖 **AI 毕业回忆** | DeepSeek/OpenAI 驱动的 6 章毕业回忆录，第二人称叙事 |
| 💬 **智能问答** | 双层检索：摘要匹配 + 按需深读，自然语言提问 |
| 💾 **本地保存** | 一键导出 Markdown，离线可读 |

---

## 🚀 快速开始

### 前置要求

- **Python 3.x**（[下载](https://python.org)）
- 或直接双击 `index.html`（无需 Python，部分功能受限）

### 一键启动

```bash
python server.py
```

或双击 `start.bat`

浏览器自动打开 `http://localhost:8081`。

### 使用流程

```
选文件夹 → 扫描完成 → 弹窗配置 API Key → 查看时间线 → 生成回忆
```

> API Key 免费获取：[platform.deepseek.com](https://platform.deepseek.com)（新用户 500 万 token）

---

## 🏗️ 技术架构

```
UniMemory AI (纯前端，零依赖)
│
├── 文件扫描层（递归 + 分批 + 去噪）
├── 摘要压缩层（结构化提取 + 缓存）
├── 时间线渲染层（学年卡片 + 叙事 + 展开）
└── AI 分析层（DeepSeek/OpenAI API）
    ├── 毕业回忆生成（6 章，~2800 字 Prompt）
    ├── 学年叙事（4 路并行）
    ├── QA 问答（双层检索）
    └── 身份扫描（学校/学号/姓名自动提取）
```

- **技术栈**：纯 HTML/CSS/JS，单文件 ~2800 行，零 npm 依赖
- **数据流**：files[] → summaryList[] → 8 大主题分组 → AI Prompt
- **缓存**：localStorage 持久化，二次打开秒载

---

## 🔒 隐私 & 安全

| 场景 | 数据流向 |
|------|---------|
| 不填 API Key | **完全离线**，数据不离开浏览器 |
| 填写 API Key | 文件名 + 日期 + 类型 + 文本片段 → DeepSeek/OpenAI API |
| 原始文件 | **永不上传**（PDF/图片/视频仅读取元数据） |

- DeepSeek 和 OpenAI 均声明 API 数据**不用于模型训练**
- 代码开源可审查，无后门无埋点

---

## 📂 项目结构

```
UniMemory-AI/
├── index.html        # 完整应用（~2800 行）
├── server.py         # 本地服务器（端口 8081）
├── start.bat         # Windows 一键启动
├── README.md         # 本文档
└── LICENSE           # MIT
```

---

## 📄 License

MIT © UniMemory AI
