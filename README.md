# 🛍️ Multimodal RAG for E-Commerce

An AI-powered shopping assistant capable of understanding both **text** and **image** queries using **Retrieval-Augmented Generation (RAG)**.

The assistant retrieves relevant products from an Amazon product dataset, understands user intent, performs semantic search using vector embeddings, and generates accurate responses using Google's Gemini model.

---

# 🚀 Features

### 🔍 Text Search
- Search products using natural language
- Semantic search with embeddings
- Brand filtering
- Price filtering
- Rating filtering
- Category filtering

Example:
```
Show Nike polo shirts under $40
```

---

### 🖼️ Image Search

Upload a product image and ask:

```
Find similar products
```

The system

- Generates an image description using Gemini Vision
- Searches similar products using vector embeddings
- Returns the closest matching products

---

### 💬 Conversation Memory

Supports follow-up questions like

```
Show Nike products

↓

Only under $40

↓

Tell me about Product 2
```

The assistant remembers previous conversations and retrieved products.

---

### 📦 Metadata Filtering

Supports filtering by

- Brand
- Price
- Rating
- Category
- Availability

Example

```
Nike shoes above 4.5 rating
```

---

### 🤖 Intelligent Query Processing

Natural language queries are converted into structured filters before retrieval.

Example

```
Show Adidas shoes below $50
```

becomes


Brand = Adidas
Price <= 50

before searching the vector database.
### ⭐ Similar Product Recommendation

The assistant retrieves semantically similar products instead of relying only on keyword search.


# 🏗️ Project Architecture

                User
                   │
      ┌────────────┴─────────────┐
      │                          │
 Text Query                 Image Query
      │                          │
      ▼                          ▼
Query Processor        Gemini Vision Captioning
      │                          │
      └────────────┬─────────────┘
                   │
          Metadata Filters
                   │
                   ▼
            Chroma Vector DB
                   │
             Top-K Retrieval
                   │
                   ▼
             Gemini 2.5 Flash
                   │
                   ▼
             Shopping Response

# 📂 Project Structure

Multimodal-RAG-Ecommerce/

│
├── backend/
│   ├── services/
│   │     ├── rag.py
│   │     ├── retriever.py
│   │     ├── query_processor.py
│   │     ├── image_query.py
│   │     ├── vision.py
│   │     ├── memory.py
│   │     ├── intent_classifier.py
│   │
│   ├── ingest.py
│   ├── app.py
│
├── frontend/
│   └── app.py
│
├── downloads/
│
├── vectorstore/
│
├── data/
│     ├── products.csv
│     ├── reviews.csv
│
├── requirements.txt
│
└── README.md

# 🧠 Technologies Used

### Backend

- Python
- FastAPI
- LangChain
- ChromaDB
- HuggingFace Embeddings
- Google Gemini API

### Frontend

- Streamlit

### AI Models

- Gemini 2.5 Flash
- BAAI/bge-base-en-v1.5 Embeddings

# Dataset

Amazon E-commerce Dataset

Contains

- 728 Products
- 6326 Reviews

Each product includes

- Product Title
- Brand
- Price
- Rating
- Description
- Features
- Customer Reviews
- Product Images

# Installation

## Clone Repository

bash
git clone https://github.com/yourusername/multimodal-rag-ecommerce.git

cd multimodal-rag-ecommerce

## Create Virtual Environment

bash
python -m venv myenv

Activate

Windows
bash
myenv\Scripts\activate

Linux
bash
source myenv/bin/activate

## Install Dependencies

bash
pip install -r requirements.txt

## Create .env
GEMINI_API_KEY=YOUR_API_KEY

# Build Vector Database

bash
python backend/ingest.py


This will

- Clean dataset
- Merge reviews
- Download product images
- Generate image captions
- Create Chroma vector database

# ▶️ Run Backend

bash
uvicorn backend.app:app --reload


Runs on
http://127.0.0.1:8000


# ▶️ Run Frontend

streamlit run frontend/app.py

---

# Example Queries

### Text Search

```
Show Nike products

Show Adidas shoes under $50

Recommend running shoes

Show polo shirts

Products above 4.5 rating

Find hoodies
```

---

### Image Search

Upload an image and ask

```
Find similar products

Cheaper alternatives

Similar Nike shoes

Products under $40
```

---

### Conversation

```
Show Nike products

↓

Only under $40

↓

Tell me about Product 2

↓

Recommend one
```

---

# Key Highlights

- Multimodal Retrieval-Augmented Generation
- Semantic Product Search
- Image-Based Product Retrieval
- Metadata Filtering
- Conversation Memory
- Retrieval Memory
- FastAPI Backend
- Streamlit Frontend
- Vector Search with ChromaDB

---

# Future Improvements

- Product Comparison
- Price Sorting
- Rating-Based Ranking
- Category Explorer
- Personalized Recommendations
- Hybrid Retrieval (BM25 + Vector Search)
- User Authentication
- Shopping Cart Integration

---

# 📸 Demo

(Add screenshots or GIFs here)

---

# 👨‍💻 Author

**Sandeep Tripathy**

B.Tech CSE

IIIT Bhubaneswar

---

# 📜 License

This project is intended for educational and portfolio purposes.