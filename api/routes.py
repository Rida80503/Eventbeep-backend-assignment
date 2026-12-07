
from pathlib import Path
from fastapi import APIRouter
from jobfeed.feed import load, search

router = APIRouter()

# Resolve the project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Load jobs once when the API module is initialized
jobs = load(BASE_DIR / "data" / "jobs.json")


@router.get("/jobs")
def get_jobs(
    city: str = None,
    q: str = None,
    fresher_only: bool = True
):
    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return sorted(
        results,
        key=lambda job: job["posted_on"],
        reverse=True
    )
