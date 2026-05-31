#Структура репо

task-tracker/
├── app/
│   ├── __init__.py
│   ├── main.py              # Инициализация FastAPI
│   ├── database.py          # SQLite engine
│   ├── models.py            # SQLAlchemy ORM-модели
│   ├── schemas.py           # Pydantic схемы запросов/ответов
│   ├── crud.py              # Бизнес-логика и операции с БД
│   └── routers/
│       ├── __init__.py
│       ├── tasks.py         # Эндпоинты задач
│       └── timelogs.py      # Эндпоинты логов времени
├── static/
│   ├── index.html
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js           # Fetch-запросы (POST/GET), обновление DOM
├── seed.py                  # Скрипт заполнения БД тестовыми данными
├── requirements.txt
├── .gitignore
└── README.md
