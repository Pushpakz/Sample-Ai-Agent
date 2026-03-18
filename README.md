# 🚀 AI Software Information Agent (Ollama)

## 📌 Overview

This project is an **AI-powered agent** that automatically gathers information about any software/tool and generates structured documentation in Markdown format.

It combines **web scraping + local LLM (Ollama)** to create a fully automated research pipeline.

---

## 🧠 How It Works

```text
User Input → Scraper → Ollama (LLM) → Markdown Generator → Output File
```

### Step-by-step:

1. User enters a software name (e.g., Docker, Kubernetes)
2. Scraper fetches relevant data from the internet
3. Ollama processes and structures the information
4. A `.md` file is generated with clean documentation

---

## ⚙️ Tech Stack

* Python
* Requests
* BeautifulSoup
* Ollama (Local LLM)

---

## 📂 Project Structure

```
ai-agent/
│── main.py
│── scraper.py
│── tools.py
│── formatter.py
│── output/
```

---

## ▶️ Setup & Installation

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd ai-agent
```

### 2. Install dependencies

```bash
pip install requests beautifulsoup4 ollama
```

### 3. Install and run Ollama

Download from: https://ollama.com

Run model:

```bash
ollama run llama3
```

---

## ▶️ Run the Project

```bash
python main.py
```

Example:

```
Enter software name: Docker
```

---

## 📄 Output

The agent generates a Markdown file:

```
output/docker.md
```

### Example Content:

```markdown
# Docker Info

## Overview
Docker is a containerization platform...

## Features
- Lightweight containers
- Portability

## Use Cases
- CI/CD pipelines
```

---

## 🎯 Features

* ✅ Automated software research
* ✅ AI-powered summarization
* ✅ Markdown documentation generation
* ✅ Runs locally (no API cost)
* ✅ End-to-end automation pipeline

---

## 🧠 Why This is an AI Agent

This system:

* Takes a **goal (user input)**
* Uses **multiple tools (scraper + LLM + formatter)**
* Executes a **multi-step workflow autonomously**

---

## 🚀 Future Scope

* Add memory and context handling
* Integrate APIs instead of scraping
* Build UI (Streamlit)
* Deploy using Docker & CI/CD

---

## 🤝 Contributing

Feel free to fork the repo and improve the project.

---

## 📬 Feedback

If you have suggestions or ideas, feel free to connect or open an issue.

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!

