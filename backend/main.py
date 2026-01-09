from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel


app = FastAPI(title="Decision Comparison API")


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Constraints(BaseModel):
    budget: str             
    traffic: str        
    ops_team: bool
    latency_sensitive: bool

OPTIONS = {
    "AWS Lambda": {
        "cost": "low",
        "scaling": "automatic",
        "ops": "minimal",
        "latency": "cold start risk"
    },
    "EC2": {
        "cost": "medium",
        "scaling": "manual",
        "ops": "high",
        "latency": "predictable"
    },
    "ECS": {
        "cost": "medium",
        "scaling": "managed",
        "ops": "medium",
        "latency": "stable"
    }
}

@app.post("/compare")
def compare(constraints: Constraints):
    results = []

    for option, details in OPTIONS.items():
        score = 0
        strengths = []
        tradeoffs = []

        
        if constraints.budget == "low" and details["cost"] == "low":
            score += 2
            strengths.append("Fits low budget")
        elif constraints.budget == "low":
            tradeoffs.append("Higher cost")

        
        if constraints.traffic == "high" and details["scaling"] in ["automatic", "managed"]:
            score += 2
            strengths.append("Handles high traffic well")
        elif constraints.traffic == "high":
            tradeoffs.append("Scaling limitations")

        
        if not constraints.ops_team and details["ops"] == "minimal":
            score += 2
            strengths.append("Low operational overhead")
        elif not constraints.ops_team:
            tradeoffs.append("Requires ops management")

        
        if constraints.latency_sensitive and details["latency"] == "predictable":
            score += 2
            strengths.append("Predictable low latency")
        elif constraints.latency_sensitive:
            tradeoffs.append("Latency unpredictability")

        results.append({
            "option": option,
            "score": score,
            "strengths": strengths,
            "tradeoffs": tradeoffs
        })

    
    results.sort(key=lambda x: x["score"], reverse=True)

    return {"comparison": results}
