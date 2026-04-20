# PakLaw-Parser ⚖️

A Python-based tool built to bridge the gap between unstructured legal documents and digital research. 

## 📌 Why I built this
In Pakistan, legal statutes like the *Civil Servants Act* or *Constitutional Amendments* are often shared as large, unsearchable text files or PDFs. This project was created to help law students and researchers instantly extract specific clauses and perform keyword analysis without manual scrolling.

## 🛠️ Features
- **Smart Extraction:** Uses Regex to isolate specific legal sections from raw text.
- **Keyword Indexing:** Quickly locate specific legal terms (e.g., "pension", "promotion", "tribunal") across an entire act.
- **Scalable Design:** Built with Object-Oriented Programming (OOP) to eventually support a RAG-based AI chatbot.

## 📂 Structure
- `src/`: Contains the core `LawParser` logic.
- `data/`: Directory for storing `.txt` versions of Pakistani statutes.

## 🚀 Getting Started
1. Clone the repository.
2. Add your legal text file to the `/data` folder.
3. Run the parser: `python src/parser.py`.

*Currently pursuing a BS in AI; building this to explore the intersection of Law and NLP.*