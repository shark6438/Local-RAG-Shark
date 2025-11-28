import os
import streamlit as st
import ollama
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.chains import RetrievalQA
from langchain_community.llms import Ollama as LangChainOllama

# === 1. 网络配置 ===
os.environ['HF_ENDPOINT'] = 'https://hf-mirror.com'
os.environ['NO_PROXY'] = 'localhost,127.0.0.1'
os.environ['no_proxy'] = 'localhost,127.0.0.1'

# === 2. 页面设置 ===
st.set_page_config(page_title="全能 Shark", page_icon="🦈")
st.title("🧠 全能 Shark (带知识库版)")
st.caption("🚀 既能陪聊，又能查文档 | RTX 3060 驱动")

# === 3. 初始化知识库 (只运行一次) ===
# 使用 @st.cache_resource 装饰器，保证刷新网页时不会重复加载模型，节省显存
@st.cache_resource
def init_rag_system():
    print("🔄 正在初始化 RAG 系统...")
    
    # 1. 准备 Embedding
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    
    # 2. 读取之前存好的数据库 (step6 生成的 shark_db)
    if os.path.exists("./shark_db"):
        db = Chroma(persist_directory="./shark_db", embedding_function=embeddings)
    else:
        # 如果没找到库，就临时现场切一个 secret.txt
        loader = TextLoader("secret.txt", encoding="utf-8")
        docs = loader.load()
        splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=0)
        texts = splitter.split_documents(docs)
        db = Chroma.from_documents(texts, embeddings)
    
    # 3. 准备 LLM
    llm = LangChainOllama(model="qwen2.5:1.5b")
    
    # 4. 组装检索链
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=db.as_retriever()
    )
    print("✅ RAG 系统初始化完毕！")
    return qa_chain

# 加载知识库
qa_chain = init_rag_system()

# === 4. 初始化聊天界面 ===
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content": "主人你好！我是拥有知识库的 Shark。你可以问我 secret.txt 里的秘密，也可以跟我闲聊～ 🦈"}
    ]

# 显示历史消息
for msg in st.session_state["messages"]:
    avatar = "🦈" if msg["role"] == "assistant" else "👤"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])

# === 5. 处理用户提问 ===
if user_input := st.chat_input("问我：WIFI密码是多少？"):
    # 显示用户问题
    st.session_state["messages"].append({"role": "user", "content": user_input})
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # 生成回答
    with st.chat_message("assistant", avatar="🦈"):
        message_placeholder = st.empty()
        message_placeholder.markdown("🦈 正在查阅知识库...")
        
        # --- 核心逻辑：直接用 RAG 链回答 ---
        # 这里的 invoke 会自动去数据库查资料，然后让 LLM 组织语言
        result = qa_chain.invoke(user_input)
        response = result['result']
        
        message_placeholder.markdown(response)
    
    # 存入历史
    st.session_state["messages"].append({"role": "assistant", "content": response})