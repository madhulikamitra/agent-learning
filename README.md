# 🧠 LLM QA Evaluation Framework  
**Promptfoo + LangChain + QA Engineering for Reliable AI Testing**

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![LangChain](https://img.shields.io/badge/langchain-0.1.0-green.svg)](https://www.langchain.com/)
[![Promptfoo](https://img.shields.io/badge/promptfoo-latest-orange.svg)](https://www.promptfoo.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🧩 Overview

This project demonstrates how to **test, debug, and evaluate LLM-based agents** using  
a combination of **LangChain** (for orchestration) and **Promptfoo** (for evaluation).  

It’s written from a **QA engineer’s perspective** — shifting from “pass/fail” thinking  
to **evaluating model accuracy, safety, and consistency** across prompts and runs.

---

## ⚙️ Features

✅ Evaluate prompt reliability across GPT models  
✅ Detect hallucinations, bias, and unsafe outputs  
✅ Track LLM latency, cost, and rubric-based quality scores  
✅ Plug into CI/CD for regression testing of AI prompts  
✅ Showcase QA mindset in LLM development

---

## 📁 Project Structure

├── simple-agent.py # Minimal working LangChain agent
├── broken-agent.py # Intentionally failing version (for testing)
├── fixed-agent.py # Corrected version with better error handling
├── promptfooconfig.yaml # Promptfoo evaluation config
├── requirements.txt # Dependencies
├── .env # OpenAI API key (excluded from Git)
└── README.md


---

## 🧰 Requirements

- Python **3.10+**
- OpenAI API key ([get one here](https://platform.openai.com/account/api-keys))
- Promptfoo CLI installed globally *(optional but recommended)*

```bash
npm install -g promptfoo
```

## Setup
```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

# 2. Create and activate a virtual environment
# Mac/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create a .env file and add your OpenAI API key
echo "OPENAI_API_KEY=sk-your-api-key" > .env
```

## Running the Agents
````bash
# Run the simple agent
python simple-agent.py

# Run the intentionally broken agent (for debugging)
python broken-agent.py

# Run the fixed agent (improved version)
python fixed-agent.py
````



