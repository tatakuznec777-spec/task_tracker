from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, tasks

# Создаем таблицы в базе данных при запуске
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Task Tracker API",
    description="API для управления задачами с JWT авторизацией",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, tags=["Authentication"])
app.include_router(tasks.router, prefix="/api/v1", tags=["Tasks"])

@app.get("/")
def read_root():
    return {"message": "Welcome to Task Tracker API. Go to /docs for Swagger UI"}