# 🌸 Preety Phool Flowers — Day 5 RAG Assistant

An AI-powered PDF question-answering assistant developed as part of the Day 5 AI Agents Workshop. It uses Retrieval-Augmented Generation (RAG) to retrieve relevant business information from a PDF and generate grounded responses using Groq.

**Business website:** [Preety Phool Flowers](https://preety-phool-flowers.vercel.app/)

## Features

- Upload and extract text from a business knowledge PDF using PyMuPDF.
- OCR fallback with Tesseract for pages without extractable text.
- Compare MiniLM and MPNet embedding models.
- Split text into 500-character chunks with 100-character overlap.
- Generate normalized embeddings using `all-MiniLM-L6-v2`.
- Store and search vectors using FAISS inner-product similarity.
- Retrieve up to three relevant chunks for each question.
- Generate concise answers with Groq (`openai/gpt-oss-20b`) and relevant chunk labels.
- Interactive chatbot with an `exit` command.
- Secure API key entry using `getpass()`.

## Technology stack

| Technology | Purpose |
| --- | --- |
| Python / Google Colab | Development and execution |
| PyMuPDF | PDF text extraction |
| Tesseract OCR, pytesseract, Pillow | Scanned-page text extraction |
| Sentence Transformers | Text embeddings |
| NumPy | Vector processing |
| FAISS | Similarity search |
| Groq API | Answer generation |

## Project structure

```text
Day-5/
├── Preety_Phool_Day5(2).ipynb
├── Preety_Phool_Knowledge(2).pdf
└── README.md
```

## RAG architecture

```mermaid
flowchart TD
    A[Business knowledge PDF] --> B[Text extraction / OCR fallback]
    B --> C[Overlapping text chunks]
    C --> D[MiniLM embeddings]
    D --> E[FAISS vector index]
    Q[Customer question] --> F[Question embedding]
    F --> E
    E --> G[Top relevant chunks]
    G --> H[Groq LLM]
    Q --> H
    H --> I[Grounded answer with chunk labels]
```

## How to run

1. Download the notebook and the knowledge PDF from this repository.
2. Open [Google Colab](https://colab.research.google.com/) and upload the `.ipynb` notebook using **File → Upload notebook**.
3. Run the cells in order to install dependencies and compare embedding models.
4. When prompted, upload `Preety_Phool_Knowledge(2).pdf` using **Choose Files**.
5. Run the chunking and FAISS indexing cells.
6. Obtain a Groq API key from [Groq Console](https://console.groq.com/keys) and paste it into the secure input prompt.
7. Run the test questions and start the interactive chatbot.
8. Type `exit` to end the chatbot session.

Never commit your API key or private business data to GitHub.

## Example questions and expected behavior

| Question | Expected response |
| --- | --- |
| What is the business name? | Preety Phool Flowers |
| What is the official website listed in the document? | https://preety-phool-flowers.vercel.app/ |
| What is the price of a rose bouquet? | The answer is not available in the PDF. |

These are expected outcomes based on the supplied PDF, not independently verified live API test results.

## Knowledge base and limitations

The supplied PDF is a demonstration knowledge base containing the business name, website, purpose and information limits. It does not contain verified product prices, catalogue details, delivery areas, order timings or cancellation policies. Replace or supplement it with verified business information for more useful customer answers.

The assistant is instructed to answer only from retrieved PDF content and report missing information rather than inventing facts. As with any LLM, its answers should still be checked. The FAISS index is built in memory each session. This notebook demonstrates PDF question answering, not live order booking or Google Sheets integration.

## Learning outcomes

- Understand retrieval-augmented generation and semantic search.
- Compare embedding models and implement document chunking.
- Build a FAISS vector index and retrieve relevant context.
- Integrate a retrieved context with an LLM for grounded answers.

---

**Day 5 | AI Agents Workshop | Preety Phool Flowers**
