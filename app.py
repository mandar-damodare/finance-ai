from fastapi import FastAPI
from pydantic import BaseModel
from llm_router import smart_route
import uvicorn

app = FastAPI(
    title="Enterprise Finance AI",
    version="1.0"
)

# ==================================================
# Request Models
# ==================================================

class ChatRequest(BaseModel):
    question: str


class AnalyzeRequest(BaseModel):
    company: str


class CompareRequest(BaseModel):
    company1: str
    company2: str


# ==================================================
# Routes
# ==================================================

@app.get("/")
def root():
    return {"message": "Enterprise Finance AI Running"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(req: ChatRequest):

    llm = smart_route("quick_chat")

    response = llm.invoke(req.question)

    text = getattr(response, "content", str(response))

    return {
        "question": req.question,
        "answer": text
    }


@app.post("/analyze")
def analyze(req: AnalyzeRequest):

    llm = smart_route("deep_analysis")

    prompt = f"""
    Analyze {req.company} as a stock investment.

    Give:
    1. Business overview
    2. Strengths
    3. Risks
    4. Valuation view
    5. Long-term opinion
    """

    response = llm.invoke(prompt)

    text = getattr(response, "content", str(response))

    return {
        "company": req.company,
        "analysis": text
    }


@app.post("/compare")
def compare(req: CompareRequest):

    llm = smart_route("valuation")

    prompt = f"""
    Compare {req.company1} vs {req.company2} as investments.

    Compare:
    - Growth
    - Valuation
    - Risks
    - Final Winner
    """

    response = llm.invoke(prompt)

    text = getattr(response, "content", str(response))

    return {
        "comparison": text
    }


# ==================================================
# Run Directly
# ==================================================

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)