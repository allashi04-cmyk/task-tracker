# task-manager
Финальный проект блока "Продвинутая web разработка на Python"

Веб-приложение для управления задачами и учёта затраченного времени. Реализует строгую бизнес-логику переходов состояний, асинхронную интерактивность и перманентное хранение данных в SQLite.

## Ключевые возможности
- **Управление задачами:** Создание, изменение статусов (`new` → `in_progress` → `completed / postponed`) с валидацией допустимых переходов.
- **Тайм-трекинг:** Фиксация затраченного времени через POST-запросы с автоматическим подсчётом суммарных минут по задаче.
- **Интерактивность:** Обновление интерфейса без перезагрузки страницы (`fetch` API + динамический рендер DOM).
- **Целостность данных:** Защита от SQL-инъекций, валидация входных данных через Pydantic, ограничения на уровне БД (`CheckConstraint`).

## Стек технологий
| Слой | Технологии |
|------|------------|
| **Frontend** | HTML5, CSS3, Vanilla JS (`async/await`, `fetch`) |
| **Backend** | FastAPI, SQLAlchemy 2.0 ORM, SQLite, Pydantic |
| **Инструменты** | `uvicorn`, `ruff`/`black`|

## Запуск
1. `git clone <repo-url> && cd task-tracker`
2. `python -m venv .venv && source .venv/bin/activate` (или `.\.venv\Scripts\activate` на Windows)
3. `pip install -r requirements.txt`
4. `python seed.py` ← создаст тестовую БД `tasks.db`
5. `uvicorn app.main:app --reload`
6. Откройте `http://127.0.0.1:8000` [в браузере](/screenshots/task-tracker.png)
