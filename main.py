from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from travel_agent.engine import create_trip_plan
from travel_agent.models import TripPlan, TripRequest

app = FastAPI(title="Travel Budget Agent", version="0.1.0")

# Serve static assets (JS, CSS, etc.)
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", include_in_schema=False)
def root() -> FileResponse:
    return FileResponse("static/index.html")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/plan", response_model=TripPlan)
def plan_trip(request: TripRequest) -> TripPlan:
    try:
        return create_trip_plan(request)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
