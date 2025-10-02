from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.middleware.cors import CORSMiddleware
import uvicorn

app = FastAPI()

# Add CORS middleware to allow requests from your WordPress site
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with your WordPress domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    with open("static/qsofa.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.get("/api/qsofa")
async def get_qsofa_calculator():
    """Endpoint that returns the qSOFA calculator HTML"""
    with open("static/qsofa.html", "r") as f:
        return HTMLResponse(content=f.read())

@app.post("/api/calculate-qsofa")
async def calculate_qsofa(request: Request):
    """API endpoint to calculate qSOFA score"""
    data = await request.json()
    
    # Get the criteria values
    respiratory_rate = int(data.get("respiratoryRate", 0))
    mentation = int(data.get("mentation", 15))
    systolic_bp = int(data.get("systolicBP", 120))
    
    # Calculate qSOFA score
    score = 0
    
    if respiratory_rate >= 22:
        score += 1
    
    if mentation < 15:
        score += 1
    
    if systolic_bp <= 100:
        score += 1
    
    # Determine risk level
    risk_level = "Low risk"
    if score >= 2:
        risk_level = "High risk"
    
    return {
        "score": score,
        "risk_level": risk_level,
        "criteria_met": [
            "Respiratory rate ≥ 22" if respiratory_rate >= 22 else None,
            "Altered mentation (GCS < 15)" if mentation < 15 else None,
            "Systolic BP ≤ 100 mmHg" if systolic_bp <= 100 else None
        ]
    }

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000)