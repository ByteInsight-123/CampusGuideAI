# 🎓 CampusGuide AI – College Rulebook & Placement Assistant

An AI-powered college assistant that helps students understand academic regulations and placement eligibility through natural-language questions.

Built using **Python, Streamlit, Groq LLM, ChromaDB, RAG, and Model Context Protocol (MCP).**

## 🚀 Features

- **AI-Powered Q&A:** Ask questions about college academic rules in natural language.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant information from uploaded PDF documents before generating answers.
- **PDF Document Processing:** Extracts and processes text from college rulebooks.
- **Placement Eligibility Checker:** Checks student eligibility against configurable criteria.
- **MCP Integration:** Uses MCP tools to support tool selection and grounded responses.
- **Streamlit Interface:** Provides a simple and interactive user interface.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | User interface |
| Groq | LLM-powered responses |
| ChromaDB | Vector database |
| RAG | Document-based question answering |
| pypdf | PDF text extraction |
| MCP | Tool integration |

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/ByteInsight-123/CampusGuideAI.git
cd CampusGuideAI
```

### 2. Create and activate a virtual environment

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using the example:

```powershell
copy .env.example .env
```

Add your Groq API key to the `.env` file.

### 5. Run tests

```bash
python -m pytest -q
```

### 6. Start the application

```bash
streamlit run app.py
```

**Note:** The first document upload downloads a small embedding model, so an internet connection is required.

## 📁 Project Structure

```text
CampusGuideAI/
│
├── app.py
├── ui.py
├── config.py
├── eligibility.py
├── eligibility.json
├── rag.py
│
├── mcp_client/
│   └── groq_mcp_client.py
│
├── mcp_server/
│   └── server.py
│
├── sample_docs/
│   └── gat_academic_rules_summary.pdf
│
├── docs/
│   └── INTERVIEW_GUIDE.md
│
├── tests/
│   └── test_core.py
│
├── .streamlit/
├── requirements.txt
├── .env.example
└── README.md
```

## 🏫 College Data – Global Academy of Technology

The project currently uses Global Academy of Technology (GAT) academic regulations as its sample college data.

- The sample PDF contains a summary of the official AY 2026–27 academic regulations.
- For complete academic information, refer to the [Official GAT Academic Regulations PDF](https://gat.ac.in/documents/Academic%20Regulations%20AY%202026-27.pdf).
- Placement criteria such as a minimum CGPA of 7 and no active backlogs are based on third-party college information.
- The 75% attendance criterion is an assumption and should be verified against official college policy.

The eligibility rules can be modified in `eligibility.json` to match the actual requirements of a college.

## 🔐 Security

- Keep your Groq API key inside `.env`.
- Never commit API keys or other secrets to GitHub.
- Use `.env.example` as a template for configuration.

## 👩‍💻 Author

**Vishma A S**

Information Science Engineering Graduate

[GitHub](https://github.com/ByteInsight-123)
