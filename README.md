# Task Tracker API

Полнофункциональное приложение для управления задачами с JWT авторизацией.

## Технологии

**Backend:**
- FastAPI (Python)
- SQLAlchemy (PostgreSQL/SQLite)
- JWT авторизация
- Pydantic валидация

**Frontend:**
- Vue.js 3
- Vite
- Axios

**DevOps:**
- Docker & Docker Compose
- GitHub Actions (CI/CD)

## Функционал

- ✅ Регистрация и авторизация (JWT)
- ✅ CRUD операции с задачами
- ✅ Статусы задач (Todo, In Progress, Done)
- ✅ Приоритеты (Low, Medium, High)
- ✅ Пагинация и фильтрация
- ✅ Привязка задач к пользователю

## Локальный запуск

### Вариант 1: Без Docker

**Backend:**
```
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload

Открой http://127.0.0.1:8000/docs для Swagger UI

```

```

**Frontend:**

cd frontend
npm install
npm run dev

Открой http://localhost:3000

```

### Вариант 2: Docker Compose

`docker-compose up --build`

Backend: http://127.0.0.1:8000/docs

Frontend: http://localhost:3000

## API Endpoints

*Authentication:*

POST /register — Регистрация
POST /token — Получение JWT токена

*Tasks:*

GET /api/v1/tasks/ — Список задач
POST /api/v1/tasks/ — Создание задачи
GET /api/v1/tasks/{id} — Получение задачи
PUT /api/v1/tasks/{id} — Обновление задачи
DELETE /api/v1/tasks/{id} — Удаление задачи


## Безопасность

- Пароли хешируются с помощью bcrypt

- JWT токены с временем жизни 30 минут

- Защита от IDOR (проверка владельца задачи)

## Автор

Кузнецова Татьяна

Обучаюсь в Школе 21 (DevOps track)

GitHub: github.com/tatakuznec777-spec
