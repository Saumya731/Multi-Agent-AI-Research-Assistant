# 🤖 Multi-Agent AI Research Assistant

An AI-powered research assistant that uses multiple intelligent agents to automate the research process. The application searches the web, analyzes information, generates a professional research report, reviews the report for quality, and creates a concise summary.

## 🚀 Features

- 🌐 Web Search for research topics
- 🔍 AI Research Agent
- ✍️ Professional Report Writer
- 📝 AI Reviewer for improving report quality
- 📄 Automatic Summary Generation
- 🤖 Multi-Agent Workflow
- 💻 Command Line Interface (CLI)

## 🛠️ Tech Stack

- Python
- LangChain
- Google Gemini API
- DDGS (DuckDuckGo Search)
- dotenv

## 📂 Project Structure

```
Multi-Agent-AI-Research-Assistant/
│
├── agents/
│   ├── researcher.py
│   ├── writer.py
│   ├── reviewer.py
│   └── summarizer.py
│
├── tools/
│   └── search.py
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Multi-Agent-AI-Research-Assistant.git
```

### 2. Navigate to the project

```bash
cd Multi-Agent-AI-Research-Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure API Key

Create a `.env` file and add your Gemini API key:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

## ▶️ Run the Project

```bash
python app.py
```

Enter a research topic when prompted:

```
Research Topic: Artificial Intelligence
```

The application will:

- Search the internet
- Generate research
- Write a professional report
- Review and improve the report
- Generate a concise summary

## 📌 Example Workflow

```
Research Topic
      │
      ▼
Web Search
      │
      ▼
Research Agent
      │
      ▼
Writer Agent
      │
      ▼
Reviewer Agent
      │
      ▼
Summary Agent
```

## 📈 Future Improvements

- PDF Report Export
- DOCX Export
- Streamlit Web Interface
- Reference & Citation Support
- Progress Bar
- Error Handling
- Multi-language Support

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome.

## 📄 License

This project is open-source and available under the MIT License.