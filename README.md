# 🏥 MediChat Pro

**MediChat Pro** is an intelligent medical document assistant that leverages Retrieval-Augmented Generation (RAG) to allow healthcare professionals and patients to upload medical PDFs and ask context-aware questions. It searches the uploaded documents' content and provides accurate, immediate answers.

🌐 **Live Demo:** [https://pavanmajji18-medichat-main-0xzj2g.streamlit.app](https://pavanmajji18-medichat-main-0xzj2g.streamlit.app)

---

## ✨ Features

- **📁 Multi-PDF Uploader:** Upload one or more medical document PDFs at the same time.
- **🔍 Semantic Search Engine:** Extract text, split into logical chunks, and index using a high-performance **FAISS** vector store with **Hugging Face** sentence-transformers (`all-mpnet-base-v2`).
- **💬 Interactive Chat Interface:** Ask questions directly to your documents with streaming-like updates and full chat history.
- **🤖 Euri AI Integration:** High-quality medical context reasoning powered by the Euri AI `gpt-4.1-nano` model.
- **🔒 Token Security & Password Protection:** Zero hardcoded keys in the codebase. All keys are loaded dynamically via environment variables or Streamlit secrets, with an optional password protection overlay to prevent unauthorized token consumption.

---

## 🛠️ Tech Stack

- **Frontend / Interface:** [Streamlit](https://streamlit.io/)
- **Document Processing:** [PyPDF](https://pypi.org/project/pypdf/)
- **Vector Database & Embeddings:** [FAISS (CPU)](https://github.com/facebookresearch/faiss) & [Hugging Face Embeddings](https://huggingface.co/)
- **RAG Orchestration:** [LangChain](https://www.langchain.com/)
- **LLM Provider:** [Euri AI](https://euri.ai/)

---

## 🚀 Getting Started (Local Development)

Follow these steps to run the application locally on your machine.

### Prerequisites

Make sure you have **Python 3.10+** installed.

### 1. Clone the Repository
```bash
git clone https://github.com/pavanmajji18/medichat.git
cd medichat
```

### 2. Create and Activate a Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Secrets
Create a `.streamlit` folder and add a `secrets.toml` file to it (this folder is ignored by git to keep your keys secure):
```bash
mkdir .streamlit
```
Inside `.streamlit/secrets.toml`, add your API key and optional local app password:
```toml
EURI_API_KEY = "your-api-key-here"
# APP_PASSWORD = "optional-password"
```

### 5. Run the App
```bash
streamlit run main.py
```
Open your browser and navigate to `http://localhost:8501`.

---

## ☁️ Public Deployment

This project is configured to deploy directly to **Streamlit Community Cloud**:

1. Push your repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io/) and log in using your GitHub account.
3. Click **New app** and select your repository (`pavanmajji18/medichat`), branch (`main`), and main file (`main.py`).
4. Click **Advanced settings...** at the bottom, and in the **Secrets** section, configure your credentials:
   ```toml
   EURI_API_KEY = "your-api-key-here"
   APP_PASSWORD = "optional-password-to-prevent-token-abuse"
   ```
5. Click **Save** and then **Deploy**!

