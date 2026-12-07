import json
from pathlib import Path
from fastapi import FastAPI, Query
from typing import Optional
from jobfeed.feed import search

app = FastAPI(title="Beep Job Feed API", version="1.0")

def load_jobs():
    """Load jobs from data/jobs.json"""
    for path in [Path("data/jobs.json"), Path("job-feed-starter/data/jobs.json")]:
        if path.exists():
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
    return []

@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(None, description="Filter by city e.g. Pune"),
    q: Optional[str] = Query(None, description="Search role or title e.g. analyst"),
    fresher_only: bool = Query(True, description="Filter for freshers only")
):
    jobs = load_jobs()
    filtered_jobs = search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
    return {
        "count": len(filtered_jobs),
        "jobs": filtered_jobs
    }

@app.get("/")
def root():
    return {"message": "Beep Job Feed API is running. Access endpoints at /jobs"}