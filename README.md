# 📚 StudyMateAI – AI-Powered Study Assistant

StudyMateAI is an AI-powered study assistant that enables students to upload study materials (PDF, PPT/PPTX, and CSV files) and ask questions in natural language. The application uses Retrieval-Augmented Generation (RAG) with Google Gemini and FAISS to provide context-aware answers based on uploaded documents.

---

## 🚀 Features

- Upload PDF, PPT/PPTX, and CSV files
- Extract text from uploaded documents
- Split text into semantic chunks
- Generate embeddings using Hugging Face
- Store embeddings in a FAISS vector database
- Ask questions about uploaded study materials
- AI-generated answers using Google Gemini
- Simple and interactive Streamlit interface

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit
- **Backend:** Python
- **LLM:** Google Gemini
- **Framework:** LangChain
- **Embeddings:** Hugging Face Sentence Transformers
- **Vector Database:** FAISS
- **Libraries:**
  - PyPDF2
  - python-pptx
  - pandas
  - python-dotenv

---

## 📂 Project Structure

```
StudyMateAI/
│── app.py
│── chatbot.py
│── gemini.py
│── utils.py
│── requirements.txt
│── README.md
│── data/
└── vectorstore/
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/StudyMateAI.git
cd StudyMateAI
```

### 2. Create a virtual environment

**Windows**

```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file in the project root.

```env
GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
```

---

## ▶️ Run the Application

```bash
streamlit run app.py
```

---

## 📖 How It Works

1. Upload study materials.
2. Extract text from documents.
3. Split text into chunks.
4. Generate embeddings.
5. Store embeddings in FAISS.
6. Retrieve relevant content.
7. Gemini generates context-aware answers.

---

## 📸 Screenshots

Add screenshots of:

- Home Page
- File Upload
- Chat Interface
- AI Response

---

## 🚀 Future Improvements

- User authentication
- Chat history
- Voice interaction
- Flashcard generation
- Quiz generation
- OCR for scanned PDFs
- Cloud storage integration
- Multi-language support

---

## 👥 Team

- Member 1 – Frontend & UI
- Member 2 – Document Processing & FAISS
- Member 3 – Gemini Integration & Testing

---

## 📜 License

This project is licensed under the MIT License.

---

## 🙏 Acknowledgements

- Google Gemini
- LangChain
- Hugging Face
- FAISS
- Streamlit

---

## ⭐ Conclusion

StudyMateAI provides an intelligent way to interact with study materials by combining Retrieval-Augmented Generation (RAG), semantic search, and Google Gemini. It enables students to quickly understand concepts, summarize notes, and retrieve accurate information from their own documents, making learning more efficient and interactive.
