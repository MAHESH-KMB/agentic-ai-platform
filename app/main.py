from typing import TypedDict
from fastapi import FastAPI
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END

class State(TypedDict, total=False):
    request: str
    route: str
    result: str

def route(state: State) -> dict:
    text = state["request"].lower()
    return {"route": "analytics" if any(w in text for w in ("data", "report", "metric")) else "research"}

def analytics(state: State) -> dict:
    return {"result": "Analytics plan: identify metrics, validate data sources, and calculate results for: " + state["request"]}

def research(state: State) -> dict:
    return {"result": "Research plan: identify sources, gather evidence, and summarize findings for: " + state["request"]}

builder = StateGraph(State)
builder.add_node("router", route)
builder.add_node("analytics", analytics)
builder.add_node("research", research)
builder.add_edge(START, "router")
builder.add_conditional_edges("router", lambda s: s["route"], {"analytics": "analytics", "research": "research"})
builder.add_edge("analytics", END)
builder.add_edge("research", END)
graph = builder.compile()

app = FastAPI(title="Agentic AI Platform")

class Request(BaseModel):
    request: str = Field(min_length=1, max_length=4000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/run")
def run(body: Request):
    return graph.invoke({"request": body.request})
