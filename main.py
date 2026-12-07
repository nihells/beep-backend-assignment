from fastapi import FastAPI
from jobfeed.feed import load, search

app = FastAPI(
    title="Beep Job Feed API",
    description="Search job opportunities by city, role and fresher eligibility.",
    version="1.0.0"
)

jobs = load()


@app.get("/")
def home():
    return {"message": "Beep Job Feed API is running"}


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = None,
    fresher_only: bool = True
):
    return search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )