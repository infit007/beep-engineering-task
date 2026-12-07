"""Backend track: expose jobfeed.feed.search as a small HTTP API.

Run: uvicorn jobfeed.api:app --reload   (or: python -m jobfeed.api)
"""
from typing import Optional

from fastapi import FastAPI

from .feed import load, search

app = FastAPI(title="Beep Job Feed API", version="1.0")


@app.get("/jobs")
def get_jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    """GET /jobs?city=Pune&q=analyst

    Filters data/jobs.json through feed.search: fresher-only by default,
    matched on city (alias/case-insensitive) and role substring, sorted newest first.
    """
    return search(load(), city=city, role_contains=q, fresher_only=fresher_only)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("jobfeed.api:app", host="127.0.0.1", port=8000)
