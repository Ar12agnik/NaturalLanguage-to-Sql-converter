# 🚀 SQL Query Generator using RAG + LangChain

> 💬 **Ask questions in plain English.**
>
> 🤖 **Get SQL generated automatically.**
>
> 🗄️ **Execute it instantly on your database.**

---

## ✨ Overview

Ever wanted to query a database without writing SQL?

This project converts **natural language** into **executable SQL queries** using **semantic search**, **embeddings**, and an **LLM**.

Instead of overwhelming the model with the entire database schema, it intelligently retrieves only the **most relevant tables** before generating SQL.

This approach is lightweight, efficient, and scales much better than sending every table to the model.

---

## 🎯 Features

✅ Natural Language → SQL

✅ Automatic Database Schema Extraction

✅ Semantic Table Retrieval using Embeddings

✅ Cosine Similarity Search

✅ Intelligent Top-K Table Selection

✅ SQL Generation using OpenRouter LLM

✅ Automatic SQL Execution

✅ Lightweight RAG Pipeline

---

# 🧠 How It Works

```text
                 User Question
                      │
                      ▼
          "Show customers with
           orders above ₹2500"
                      │
                      ▼
        Generate Query Embedding
                      │
                      ▼
      Generate Table Embeddings
                      │
                      ▼
        Cosine Similarity Search
                      │
                      ▼
      Select Top Relevant Tables
                      │
                      ▼
      Send Schema + Question to LLM
                      │
                      ▼
          Generate SQL Query
                      │
                      ▼
            Execute on MySQL
                      │
                      ▼
              Return Results 🎉
```

---

# 🛠️ Tech Stack

| Technology      | Purpose               |
| --------------- | --------------------- |
| 🐍 Python       | Core Programming      |
| 🦜 LangChain    | LLM Framework         |
| 🤗 Hugging Face | Sentence Embeddings   |
| 🌐 OpenRouter   | LLM API               |
| 📊 Scikit-learn | Cosine Similarity     |
| 🔢 NumPy        | Numerical Operations  |
| 🗄️ MySQL       | Database              |
| 🔐 dotenv       | Environment Variables |

---

# 📂 Project Structure

```text
.
├── main.py                # Main pipeline
├── sql_functions.py       # Database helper functions
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/Ar12agnik/NaturalLanguage-to-Sql-converter.git
cd NaturalLanguage-to-Sql-converter
```

Create a virtual environment

```bash
uv venv
source .venv/bin/activate
```

Install dependencies

```bash
uv pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file.

```env
OPENROUTER_API_KEY=your_api_key

HOST=localhost
USER=root
PASSWORD=your_password

```
Change the database name from "Test_db" when running
---

# ▶️ Running the Project

```bash
python main.py
```

Example

```text
write your input:
List all customers whose total amount is greater than 2300
```

Output

```text
[('Alice',), ('John',), ('David',)]
```

---

# 📸 Pipeline

```text
          English Question
                 │
                 ▼
          HuggingFace Embeddings
                 │
                 ▼
          Cosine Similarity
                 │
                 ▼
         Top-2 Relevant Tables
                 │
                 ▼
          OpenRouter LLM
                 │
                 ▼
          SQL Generation
                 │
                 ▼
          MySQL Execution
                 │
                 ▼
             Final Result 🎉
```

---

# 🚀 Future Improvements

* 🔥 Replace manual retrieval with FAISS
* 📚 ChromaDB support
* ⚡ Cache embeddings
* 🧠 Query validation
* 📝 SQL explanation mode
* 🌍 PostgreSQL support
* 📊 Streamlit Dashboard
* ⚙️ FastAPI backend
* 💬 Conversational memory
* 📈 Dynamic Top-K Retrieval

---

# 📦 Dependencies

* langchain-huggingface
* langchain-openrouter
* sentence-transformers
* scikit-learn
* numpy
* mysql-connector-python
* python-dotenv

---

# 🏆 What I Learned

During this project I implemented:

* ✅ Sentence Embeddings
* ✅ Vector Representations
* ✅ Cosine Similarity
* ✅ Semantic Search
* ✅ Retrieval-Augmented Generation (RAG)
* ✅ Prompt Engineering
* ✅ SQL Generation using LLMs
* ✅ LangChain Integration
* ✅ MySQL Automation

---

# 🙌 Acknowledgements

Built using:

* 🦜 LangChain
* 🤗 Hugging Face
* 🌐 OpenRouter
* 📊 Scikit-learn
* 🗄️ MySQL

---

# ⭐ If you like this project...

Give it a ⭐ on GitHub!

It motivates me to build more AI-powered applications. 🚀
