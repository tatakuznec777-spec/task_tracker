# 📋 Task Tracker — Интеллектуальный планировщик задач

Полнофункциональное веб-приложение для управления задачами с интуитивным интерфейсом, календарём и аналитикой.

![Vue.js](https://img.shields.io/badge/Vue.js-3.4-4FC08D?logo=vue.js&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109-009688?logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-4169E1?logo=postgresql&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-CI/CD-2088FF?logo=github-actions&logoColor=white)

## ✨ Возможности приложения

### Управление задачами

- ✅ **CRUD операции** — создание, чтение, обновление, удаление
- 🔄 **Drag & Drop** — перетаскивание задач между статусами
- 🎯 **Приоритеты** — низкий, средний, высокий (с цветовой индикацией)
- 📅 **Дедлайны** — установка дат выполнения с визуальным контролем просрочки
- 🔍 **Поиск** — мгновенный поиск по названию и описанию
- 🎚️ **Фильтры** — по статусу, приоритету, дате
- 📈 **Сортировка** — по дате создания, приоритету, дедлайну

### 📆 Календарь

- Интерактивный календарь с навигацией по месяцам
- Подсветка текущей даты
- Визуальная индикация дней с задачами
- Фильтрация задач по выбранной дате

### 📈 Аналитика и прогресс

- **Прогресс-бар** — процент выполненных задач
- **Статистика** — общее количество и выполненные задачи
- **Индикаторы просрочки** — автоматическое выделение просроченных задач

### 🎨 Интерфейс

- 🌙 **Тёмная тема** — переключение между светлой и тёмной темой
- 📱 **Адаптивный дизайн** — корректное отображение на всех устройствах
- 🖨️ **Экспорт в PDF** — печать списка задач через браузер
- 💾 **Экспорт в JSON** — резервное копирование данных

### 🔐 Безопасность

- JWT аутентификация
- Хеширование паролей (bcrypt)
- Изоляция данных пользователей

## 🛠 Технологический стек

### Backend

- **FastAPI** — современный async веб-фреймворк
- **SQLAlchemy** — ORM для работы с БД
- **PostgreSQL** — основная база данных
- **Pydantic** — валидация данных
- **Passlib + bcrypt** — хеширование паролей
- **Python-JOSE** — работа с JWT токенами

### Frontend

- **Vue.js 3** — реактивный фреймворк
- **Composition API** — современный подход к компонентам
- **Vite** — быстрая сборка и HMR
- **Axios** — HTTP-клиент
- **VueDraggable** — drag-and-drop функциональность
- **CSS3** — кастомные свойства (CSS Variables) для тем

### DevOps

- **Docker & Docker Compose** — контейнеризация
- **GitHub Actions** — CI/CD пайплайны
- **Automated Testing** — автоматические тесты при каждом коммите

## 📁 Структура проекта

```
task_tracker/
── backend/
│ ├── app/
│ │ ├── main.py # FastAPI приложение
│ │ ├── models.py # SQLAlchemy модели
│ │ ├── schemas.py # Pydantic схемы
│ │ ├── crud.py # Операции с БД
│ │ ├── auth.py # JWT логика
│ │ └── database.py # Подключение к БД
│ ├── requirements.txt
│ └── Dockerfile
├── frontend/
│ ├── src/
│ │ ├── App.vue # Главный компонент
│ │ ├── components/
│ │ │ └── Calendar.vue # Компонент календаря
│ │ └── main.js
│ ├── package.json
│ ├── vite.config.js
│ └── Dockerfile
├── .github/
│ ── workflows/
│ ├── frontend-ci.yml # CI для фронтенда
│ └── backend-ci.yml # CI для бэкенда
├── docker-compose.yml
└── README.md

```

## 🚀 Быстрый старт

### Вариант 1: Docker Compose (Рекомендуется)

```bash
# Клонировать репозиторий
git clone https://github.com/tatakuznec777-spec/task_tracker.git
cd task_tracker

# Запустить всё одной командой
docker-compose up --build

# Приложение доступно:
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs

```

### Вариант 2: Локальная разработка

```
# Backend

cd backend

# Создать виртуальное окружение
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Установить зависимости
pip install -r requirements.txt

# Запустить сервер
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Frontend

cd frontend

# Установить зависимости
npm install

# Запустить dev-сервер
npm run dev

# Открыть http://localhost:3000

```

Пример запроса

```
# Создание задачи

curl -X POST "http://localhost:8000/api/v1/tasks/" \
 -H "Authorization: Bearer YOUR_JWT_TOKEN" \
 -H "Content-Type: application/json" \
 -d '{
"title": "Изучить Vue.js 3",
"description": "Пройти модуль по Composition API",
"priority": "high",
"due_date": "2026-08-01"
}'

```

### 🔧 Переменные окружения

_Backend (.env)_

```
DATABASE_URL=postgresql://user:password@localhost:5432/task_tracker
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

_Frontend_

```
// vite.config.js
server: {
proxy: {
'/api': {
target: process.env.API_TARGET || 'http://localhost:8000',
changeOrigin: true,
}
}
}
```

### Roadmap:

- Подзадачи (чек-листы внутри задач)

- Уведомления о приближении дедлайна

- Теги и категории для задач

- Совместный доступ к задачам

- Мобильное приложение (Vue Native)

- Интеграция с Google Calendar

### Вклад

Проект создан в образовательных целях в рамках обучения в Школе 21 (DevOps track).

Pull Request'ы приветствуются! Для серьёзных изменений сначала создайте Issue.

### Лицензия

MIT License — см. файл LICENSE для деталей.

### Автор

Кузнецова Татьяна

🎓 Студент Школы 21 (DevOps track)

💻 GitHub: @tatakuznec777-spec

📧 Контакты

- Email: [engy666@yandex.ru]

- Telegram: @kuznetstati
