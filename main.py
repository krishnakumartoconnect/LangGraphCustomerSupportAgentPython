from fastapi import FastAPI, HTTPException
from models.api_models import QueryRequest, QueryResponse
from services.support_service import SupportService

app = FastAPI(title="Customer Support API with LangGraph")

support_service = SupportService()

@app.post("/support", response_model=QueryResponse)
def handle_support(request: QueryRequest):
    try:
        result = support_service.run_query(request.query)
        return {
            "category": result["category"],
            "sentiment": result["sentiment"],
            "response": result["response"]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
