from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from .crud import fetch_activities, fetch_top_websites, fetch_users, fetch_daily_activity, fetch_student_summary
from .schemas import ActivityRecord, ActivityResponse, TopWebsite
import os

app = FastAPI(title="User History Dashboard API")

# Configure CORS for production
ALLOWED_ORIGINS = os.environ.get("ALLOWED_ORIGINS", "http://localhost:5173,*").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/activities", response_model=ActivityResponse)
def get_activities(
    username: int = Query(None),
    start_date: str = Query(None, description="YYYY-MM-DD"),
    end_date: str = Query(None, description="YYYY-MM-DD"),
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=500)
):
    data, total_count = fetch_activities(username, start_date, end_date, page, page_size)
    return {"data": data, "page": page, "page_size": page_size, "count": total_count}

@app.get("/top-websites", response_model=list[TopWebsite])
def top_websites(
    start_date: str = Query(..., description="YYYY-MM-DD"),
    end_date: str = Query(..., description="YYYY-MM-DD"),
    username: int = Query(None),
    limit: int = Query(20, ge=1, le=50)  # default increased to 20
):
    return fetch_top_websites(start_date, end_date, username, limit)

@app.get("/users", response_model=list[int])
def get_users():
    return fetch_users()

@app.get("/daily-activity")
def get_daily_activity(
    start_date: str = Query(..., description="YYYY-MM-DD"),
    end_date: str = Query(..., description="YYYY-MM-DD"),
    username: int = Query(None)
):
    return fetch_daily_activity(start_date, end_date, username)

@app.get("/student-summary/{username}")
def get_student_summary(username: int):
    return fetch_student_summary(username)