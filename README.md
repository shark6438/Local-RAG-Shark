# 🦈 Local-RAG-Shark: 基于本地大模型的知识库问答助手

> 一个运行在 RTX 3060 Laptop 上的全栈本地化 RAG 应用。
> 集成了 LLM 推理、向量数据库检索与 Streamlit 交互界面。

![项目状态](https://img.shields.io/badge/Status-Finished-green)
![Python](https://img.shields.io/badge/Python-3.10-blue)
![Device](https://img.shields.io/badge/Device-RTX%203060-76b900)

## 📖 项目简介

这是一个完全本地运行的 AI 智能助手项目。针对个人隐私保护和有限算力（6GB 显存）场景，本项目采用 **Quantized LLM (量化大模型)** 结合 **RAG (检索增强生成)** 技术，实现了一个既能进行情感陪伴，又能基于私有文档（如 `secret.txt`）回答问题的智能系统。

核心亮点：
*   **0 成本本地部署**：无需 OpenAI API Key，完全离线运行（基于 Ollama）。
*   **私有知识库**：支持动态加载本地 TXT/文档，构建专属向量数据库。
*   **沉浸式交互**：通过 Prompt Engineering 赋予 AI "Shark" 专属恋爱/助手人设。
*   **工程化解决**：解决了 Windows 环境下的网络代理冲突、显存管理及依赖地狱问题。

## 🛠️ 技术栈

*   **LLM 推理引擎**: Ollama (Qwen2.5-1.5B)
*   **应用框架**: LangChain
*   **向量数据库**: ChromaDB
*   **Embedding 模型**: Sentence-Transformers (all-MiniLM-L6-v2)
*   **前端界面**: Streamlit
*   **开发环境**: Anaconda + PyTorch (CUDA)

## 🚀 快速开始

### 1. 环境准备
确保你的电脑已安装 [Ollama](https://ollama.com/) 并拉取了模型：
```bash
ollama run qwen2.5:1.5b
```

### 2. 安装依赖

建议创建一个新的 Conda 环境：

conda create -n ai_shark python=3.10
conda activate ai_shark
pip install -r requirements.txt

### 3. 准备知识库

在项目根目录下创建一个 secret.txt 文件，写入你想让 AI 知道的私有信息。例如：

WIFI密码是：shark_love_3060
Shark 最喜欢的食物是：麻辣小龙虾

### 4. 启动应用

运行以下命令启动 Web 界面：

streamlit run app.py

##     成果展示

![image-20251128090954829](C:\Users\28699\AppData\Roaming\Typora\typora-user-images\image-20251128090954829.png)