import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import assignments, auth, classes, lessons, problems, topics, users

app = FastAPI(title="MathPractice API")


def allowed_origins():
    # local frontend (VS Code Live Server or python -m http.server)
    origins = ["http://localhost:5500", "http://127.0.0.1:5500",
               "http://localhost:8080", "http://127.0.0.1:8080"]
    # deployed frontend, e.g. FRONTEND_URL=mathpractice-web.onrender.com
    for item in os.getenv("FRONTEND_URL", "").split(","):
        item = item.strip().rstrip("/")
        if item:
            origins.append(item if item.startswith("http") else f"https://{item}")
    return origins


app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins(),
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(topics.router)
app.include_router(problems.router)
app.include_router(assignments.router)
app.include_router(lessons.router)
app.include_router(classes.router)


@app.get("/")
def root():
    return {"message": "MathPractice API is running. Open /docs"}
