# LangChain_Text_Splitters

This project is part of my learning journey in Generative AI, where I explored how to **split large text into smaller chunks using LangChain Text Splitters**.

While working with LLMs (especially in RAG systems), I realized that models cannot process very large text at once. That’s where **text splitting** becomes important. This project helped me understand different ways to split text effectively based on structure, length, and meaning.

---

## 📌 What are Text Splitters?

Text Splitters break large documents into smaller chunks so they can be processed by LLMs.

They are especially important in **RAG (Retrieval-Augmented Generation)** because:

* LLMs have token limits
* Smaller chunks improve retrieval accuracy
* Better chunking = better answers

👉 In simple terms: **They help LLMs understand large data efficiently.**

---

## 🧠 Types of Splitting Covered

### 🔹 1. Structure-Based Splitting (Recommended)

File: `text_structure_based.py`

* Uses `RecursiveCharacterTextSplitter`
* Splits text based on character size (chunk_size=500)
* Maintains structure as much as possible

👉 Use case: General-purpose splitting for most applications

---

### 🔹 2. Length-Based Splitting

File: `length_based.py`

* Uses `CharacterTextSplitter`
* Splits PDF into fixed-size chunks (200 characters)
* No overlap

👉 Use case: Simple and predictable chunk sizes

---

### 🔹 3. Semantic-Based Splitting

File: `semantic_meaning_based.py`

* Uses `SemanticChunker`
* Splits text based on **meaning and topic changes**
* Uses embeddings + statistical threshold

👉 Example:

* Engineering → Football → Pollution
* Splitter detects topic boundaries automatically

👉 Use case: When context and meaning are important

⚠️ Note: Requires embeddings model and API key.

---

### 🔹 4. Python Code Splitting

File: `python_code_splitting.py`

* Language-aware splitting (`Language.PYTHON`)
* Keeps functions, classes, and logic intact

👉 Use case: Working with code (avoids breaking syntax)

---

### 🔹 5. Markdown Splitting

File: `markdown_splitting.py`

* Language-aware splitting (`Language.MARKDOWN`)
* Preserves headers, lists, and code blocks

👉 Use case: Documentation, README files, structured text

---

## ⚖️ Comparison Table

| Splitter Type                  | Based On           | Best For                      |
| ------------------------------ | ------------------ | ----------------------------- |
| RecursiveCharacterTextSplitter | Structure          | General-purpose (recommended) |
| CharacterTextSplitter          | Length             | Fixed-size chunking           |
| SemanticChunker                | Meaning            | Context-aware splitting       |
| Python Splitter                | Code structure     | Source code                   |
| Markdown Splitter              | Document structure | Documentation & markdown      |

---

## 🤔 When to Use What?

* **RecursiveCharacterTextSplitter** → Default choice (balanced & reliable)
* **CharacterTextSplitter** → When fixed chunk size is needed
* **SemanticChunker** → When meaning/context matters (RAG optimization)
* **Python Splitter** → When working with code files
* **Markdown Splitter** → When working with structured docs

---

## ⚙️ Setup

1. Clone the repository

2. Install dependencies:

```bash id="x7p2l1"
pip install -r requirements.txt
```

3. Create a `.env` file:

```env id="m3k9z4"
MISTRAL_API_KEY=your_api_key_here
```

👉 Required for semantic splitting (embeddings).

---

## ▶️ How to Run

Run any file individually:

```bash id="q8n4c2"
python text_structure_based.py
python length_based.py
python semantic_meaning_based.py
python python_code_splitting.py
python markdown_splitting.py
```

---

## 📊 Expected Output

* **Structure-based** → Balanced text chunks
* **Length-based** → Fixed-size chunks
* **Semantic-based** → Topic-based chunks
* **Python splitter** → Clean code blocks
* **Markdown splitter** → Structured documentation chunks

---

## 💡 What I Learned

* Why text splitting is critical for RAG systems
* Difference between structure-based, length-based, and semantic splitting
* How chunking affects retrieval quality
* How to handle code and markdown differently from plain text
* Why embeddings are needed for semantic understanding

This project helped me understand how to prepare data before feeding it into LLMs, which is a key step in building real-world AI applications.

---
Exploring LangChain text splitters for structure, length, semantic, and language-aware chunking in RAG pipelines.

⭐ This is part of my journey in learning Generative AI and building practical AI systems.
