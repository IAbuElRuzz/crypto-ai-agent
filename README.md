
# 🪙 Crypto Token Analyzer API

A FastAPI microservice that uses LangChain and OpenAI to analyze crypto tokens using real-time data.

This project is a **FastAPI-based service** that uses **LangChain + OpenAI LLMs** to analyze cryptocurrency tokens.  
It fetches real-time token data from the **CoinGecko API**, processes it through a **LangChain agent**, and stores results in a **database** for future reference.  

---

## 🚀 Features

- Fetch **real-time token price data** (via CoinGecko).
- Use **LangChain agents** for AI-powered analysis:
  - Short-term price prediction  
  - Buy/Sell signal  
  - Market sentiment  
  - Risk level with reasoning  
- Store analysis records in a SQL database.
- Provide a clean **REST API** with FastAPI.

---

## 📦 Tech Stack

- **FastAPI** – REST API framework  
- **LangChain** – Agent and LLM orchestration  
- **OpenAI GPT (gpt-3.5-turbo / gpt-4)** – LLM for reasoning & analysis  
- **SQLAlchemy** – ORM for database operations  
- **CoinGecko API** – Real-time crypto market data  
- **SQLite / Postgres** – (configurable) database for persistence  

---

## 🛠️ Installation

### 1. Clone the repo
```bash
git clone https://github.com/yourusername/crypto-token-analyzer.git
cd crypto-token-analyzer
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup environment variables
Create a `.env` file with your OpenAI API key:
```env
OPENAI_API_KEY=your_api_key_here
```

---

## ▶️ Running the App

Start the FastAPI server:
```bash
uvicorn main:app --reload
```

The API will be available at:
```
http://127.0.0.1:8000
```

Interactive docs available at:
```
http://127.0.0.1:8000/docs
```

---

## 📖 API Endpoints

### **POST /analyze**
Analyze a token and store results.

**Request:**
```json
{
  "token": "bitcoin"
}
```

**Response:**
```json
{
  "analysis": "Bitcoin shows bullish momentum... (LLM-generated analysis)",
  "record_id": 1
}
```

---

## 🗄️ Database

- The app stores results in a database using SQLAlchemy.  
- `AnalysisRecord` keeps track of token name + generated analysis.  
- Default engine: SQLite (can be switched to Postgres/MySQL).  

---

## 🔮 Roadmap

- [ ] Add historical analysis for trends  
- [ ] Implement user authentication  
- [ ] Support multiple AI models (Anthropic, Gemini)  
- [ ] Add sentiment analysis from Twitter/Reddit  

---

## ⚠️ Disclaimer

This project is **for educational purposes only**.  
It does **not provide financial advice**. Always do your own research before making investment decisions.
