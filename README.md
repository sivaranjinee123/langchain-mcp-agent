# 🤖 LangChain MCP Agent

A beginner-friendly **Agentic AI learning project** built with **Python**, **LangChain**, and **Model Context Protocol (MCP)**. This repository documents my hands-on journey of learning how AI agents work, how they interact with tools, and how MCP enables communication between agents and external services.

> 🚀 This project is part of my Agentic AI learning journey.

---

## 📖 About the Project

The goal of this project is to explore the fundamentals of **Agentic AI** by building a simple AI agent using LangChain.

In this project, I experimented with:

- Building AI agents using LangChain
- Understanding the Model Context Protocol (MCP)
- Creating a simple MCP math server
- Managing environment variables using `.env`
- Running and testing Python-based AI applications

This repository is intended for learning and experimentation rather than production use.

---

## ✨ Features

- 🤖 Basic LangChain Agent
- 🔌 Model Context Protocol (MCP) integration
- ➕ MCP Math Server
- 🔐 Secure API key management using `.env`
- 🐍 Pure Python implementation
- 📚 Beginner-friendly project structure

---

## 📂 Project Structure

```text
langchain-mcp-agent/
│
├── agent.py
├── agent_old.py
├── mcp_math_server.py
├── .env
├── .gitignore
└── README.md
```

---

## 🛠️ Technologies Used

- Python
- LangChain
- Model Context Protocol (MCP)
- python-dotenv

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/sivaranjinee123/langchain-mcp-agent.git
```

### 2. Navigate to the project

```bash
cd langchain-mcp-agent
```

### 3. Create a virtual environment

```bash
python -m venv langchain-env
```

### 4. Activate the virtual environment

**Windows**

```bash
langchain-env\Scripts\activate
```

**Linux/macOS**

```bash
source langchain-env/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Create a `.env` file

Add your API key(s):

```env
OPENAI_API_KEY=your_api_key
```

or

```env
GOOGLE_API_KEY=your_api_key
```

### 7. Run the project

```bash
python agent.py
```

---

## 📚 What I Learned

Through this project, I gained hands-on experience with:

- Understanding AI agents
- LangChain fundamentals
- MCP architecture and workflow
- Tool calling concepts
- Environment variable management
- Python project organization

---

## 🎯 Future Improvements

- Add multiple MCP tools
- Integrate additional LLM providers
- Implement memory support
- Improve error handling
- Build a web interface
- Add more real-world agent examples

---

## 📌 Note

This repository is a **learning project** created to explore Agentic AI concepts and practice building AI-powered applications using LangChain and MCP.

---

## 👩‍💻 Author

**Sivaranjinee Srinivasan**

- GitHub: https://github.com/sivaranjinee123

---

⭐ If you found this repository helpful, consider giving it a star!
