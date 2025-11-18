from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from app.core.database import engine, Base, get_db
from app.models.user import User
from app.api.routes.auth import router as auth_router

# Создание таблиц
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Application", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем маршруты аутентификации
app.include_router(auth_router, prefix="/auth", tags=["auth"])

@app.get("/")
async def root():
    return {"message": "FastAPI Application", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/users")
async def get_users(db: Session = Depends(get_db)):
    users = db.query(User).all()
    return {"users": len(users)}

# Исправляем на GET метод для тестирования БД
@app.get("/test-db")
async def test_db(db: Session = Depends(get_db)):
    # Простая проверка работы БД
    user_count = db.query(User).count()
    return {"user_count": user_count, "database": "working"}