
# 📘 Student Assistant – Backend

The **Student Assistant** backend is a Flask-based API that powers the Student Assistant web application. It integrates Retrieval-Augmented Generation (RAG) with Large Language Models (LLMs) to provide Saarland University students with intelligent, context-aware answers to their queries.

---

## 🚀 Technologies Used

* **Python Flask** – Lightweight backend web framework
* **OpenAI GPT-3.5** – Natural language processing
* **ChromaDB** – High-performance vector database for semantic search
* **LangChain** – Framework for working with LLM-powered apps
* **Docker & Docker Compose** – Containerization and orchestration

---

## ✨ Features

* **Intelligent Query Resolution** – Uses RAG with LLMs for accurate answers
* **Knowledge Base** – Integrates crawled content from Saarland University websites (mainly CS department)
* **Multilingual Support** – Handles queries in German and English
* **Crawler Integration** – Populate ChromaDB with university content

---

### 🔧 The Manual Way (local setup)

1. **Navigate to backend**

   ```bash
   cd backend
   ```

2. **Create virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate    # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the backend server**

   ```bash
   python run.py
   ```

The backend will be available at [http://localhost:5000](http://localhost:5000).

---

## 🌐 About Crawling

To populate ChromaDB with content:

1. Navigate to backend:

   ```bash
   cd backend
   ```

2. Install playwright (required for crawling):

   ```bash
   playwright install
   ```

3. Run the crawler:

   ```bash
   python crawler_main.py
   ```

> ℹ️ By default, the crawler only scrapes a **small subset of German pages**.
> You can expand it by changing the `"simple"` argument in `crawler_main.py` to another string.

---

## 📌 Example Queries

Once data is loaded, you can try queries like:

* **German**

  * „Was sind die Voraussetzungen für ein Bachelorstudium in Informatik?“
  * „Wie gut ist Informatik an der Universität des Saarlandes?“

* **English**

  * “What are the entry requirements for a Master’s in Computer Science at Saarland University?”

---

## ⚠️ Limitations / Future Work

* Some overlap in retrieved results between bachelor’s and master’s programs
* Large crawls may introduce irrelevant matches → potential fix: separate collections per department
* Mixed English/German answers – needs better language handling

---

## 📚 Resources

* [Flask Docs](https://flask.palletsprojects.com/)
* [ChromaDB](https://www.trychroma.com/)
* [LangChain](https://www.langchain.com/)
* [Docker Compose](https://docs.docker.com/compose/)

