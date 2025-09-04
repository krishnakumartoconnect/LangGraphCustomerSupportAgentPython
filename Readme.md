# AI-Powered Customer Support API

An intelligent, modular, and scalable customer support API built with **FastAPI**, **LangGraph**, and **OpenAI GPT-4o**.

This system:
- Categorizes customer queries into **Technical**, **Billing**, or **General**
- Analyzes sentiment: **Positive**, **Neutral**, or **Negative**
- Responds with generated text or escalates to a human agent
- Uses **LangGraph** to orchestrate flow, and **OpenAI LLM** for reasoning

## Tech Stack

| Component        		| Description                          |
|-----------------------|--------------------------------------|
| FastAPI          		| RESTful Python API framework         |
| LangGraph        		| Flow-based state orchestration       |
| LangChain + OpenAI 	| AI text generation (GPT-4o)          |
| Pydantic         		| Schema validation                    |
| Python 3.10+     		| Core language                        |
| Dotenv           		| Secure configuration loading         |


## Project Structure

project/
│
├── main.py # FastAPI entry point
├── .env # OpenAI API key
│
├── core/
│ ├── config.py # Env loader
│ └── graph_builder.py # LangGraph workflow
│
├── services/
│ ├── support_service.py # Runs LangGraph query
│ └── handlers.py # Categorize, sentiment, response logic
│
├── models/
│ ├── state.py # Internal State definition
│ └── api_models.py # Pydantic request/response models


## Environment Setup

Create a `.env` file:
OPENAI_API_KEY=your-openai-api-key

Install dependencies:
pip install fastapi uvicorn langgraph langchain-core langchain-openai python-dotenv
OR
pip install -r requirements.txt

Run the server:
uvicorn main:app --reload

Swagger UI: 
http://localhost:8000/docs

## API Endpoint

Send a customer query. Returns category, sentiment, and AI-generated response.

Request:

{
  "query": "Can you resend my invoice?"
}

Response:

{
  "category": "Billing",
  "sentiment": "Neutral",
  "response": "Sure! You can find your invoice in your email or account dashboard."
}

## Dockerfile

### Setup Docker Image

FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]

### Run Docker


docker build -t support-api .
docker run -p 8000:8000 support-api

### Call Client call with curl

curl -X POST http://localhost:8000/support \
     -H "Content-Type: application/json" \
     -d '{"query": "Why was I charged twice?"}'
	 
## License
MIT License – Use freely with attribution.

## Author
Krishna Kumar & ChatGPT
Modern AI Architectures with LangGraph + FastAPI
Inspired by OpenAI patterns for production LLM apps.
