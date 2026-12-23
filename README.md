# ✍️ AI Writing Assistant

An AI-powered writing assistant built using **Python, Streamlit, and Groq API**. This application helps users generate professional emails, summarize text, correct grammar, and rewrite content using Large Language Models (LLMs).

## 🚀 Features

### 1. 📧 AI Email Generator
- Generate professional emails.
- Create job application emails.
- Generate leave request emails.
- Write follow-up emails.

### 2. 📝 AI Text Summarizer
- Generate short summaries.
- Create detailed summaries.
- Extract important key points.
- Simplify lengthy content.

### 3. ✅ AI Grammar Corrector
- Correct grammatical errors.
- Fix punctuation mistakes.
- Improve sentence structure.
- Convert text into professional English.

### 4. 🔄 AI Text Rewriter
- Professional writing style.
- Friendly writing style.
- Simple English.
- Formal writing.
- Creative writing.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend Programming |
| Streamlit | Web Application |
| Groq API | LLM Integration |
| GPT-OSS 20B | Text Generation |
| python-dotenv | Environment Variable Management |
| GitHub | Version Control |
| Streamlit Community Cloud | Deployment |

## 📂 Project Structure

```text
ai-writing-assistant/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or higher
- Git
- Groq API Key

### 1. Clone the Repository

```bash
git clone https://github.com/basith0212/ai-writing-assistant.git
```

### 2. Navigate to Project Directory

```bash
cd ai-writing-assistant
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
```

Get your API key from:

https://console.groq.com/keys

### 7. Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

## ☁️ Deployment

This application can be deployed using **Streamlit Community Cloud**.

Deployment process:

1. Upload the project to GitHub.
2. Connect your GitHub repository to Streamlit Community Cloud.
3. Select `app.py` as the main application file.
4. Add your `GROQ_API_KEY` under Streamlit Secrets.
5. Deploy the application.

Streamlit Cloud:

https://share.streamlit.io/

## 🔐 Security

- API keys are stored using environment variables.
- `.env` files are excluded from GitHub.
- Streamlit Secrets are used for cloud deployment.
- No database or user authentication is required.

## 🎯 Project Objectives

- Understand Large Language Model integration.
- Learn prompt engineering.
- Build interactive GenAI applications.
- Integrate external LLM APIs.
- Deploy GenAI applications using Streamlit Community Cloud.

## 👨‍💻 Author

**Mohammed Basith Ali**

- GitHub: https://github.com/basith0212
- LinkedIn: https://linkedin.com/in/mohammed-basith-733779246

## 📜 License

This project is intended for educational and learning purposes.