from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from models import AnalysisRecord
from database import SessionLocal, Base, engine
from pydantic import BaseModel
from langchain.agents import initialize_agent, Tool
from langchain_community.chat_models import ChatOpenAI
from langchain.agents.agent_types import AgentType
import requests

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



def get_token_info(token: str):
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = {"vs_currency": "usd", "ids": token.lower()}
    r = requests.get(url, params=params).json()
    if not r:
        return "No data found."
    t = r[0]
    return (
        f"Token: {t['name']} ({t['symbol'].upper()})\n"
        f"Price: ${t['current_price']}\n"
        f"24h Change: {t['price_change_percentage_24h']}%\n"
        f"Market Cap: ${t['market_cap']}\n"
        f"Volume: ${t['total_volume']}"
    )

token_data_tool = Tool.from_function(
    name="Crypto Token Info",
    func=get_token_info,
    description="Use this to get real-time price and data for major crypto tokens."
)

#llm = ChatOpenAI(temperature=0.3, model="gpt-4")
llm = ChatOpenAI(temperature=0.3, model="gpt-3.5-turbo")



agent = initialize_agent(
    tools=[token_data_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

class QueryModel(BaseModel):
    token: str

@app.post("/analyze")
def analyze_token(query: QueryModel, db: Session = Depends(get_db)):
    question = f"""
    Analyze the token {query.token} and provide:
    - short-term price prediction
    - buy/sell signal
    - market sentiment
    - risk level
    Explain your reasoning.
    """
    result = agent.run(question)
    record = AnalysisRecord(token=query.token, result=result)
    db.add(record)
    db.commit()
    db.refresh(record)
    return {"analysis": result, "record_id": record.id}

