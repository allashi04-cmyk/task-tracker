from app.database import SessionLocal, init_db
from app.models import Project, Task, TimeLog

init_db()
db = SessionLocal()
try:
    p1 = Project(name="Проект Alpha")
    p2 = Project(name="Проект Beta")
    db.add_all([p1, p2])
    db.flush()

    t1 = Task(title="Настроить CI/CD", project_id=p1.id, status="new")
    t2 = Task(title="Рефакторинг моделей", project_id=p2.id, status="in_progress")
    t3 = Task(title="Добавить логирование", project_id=p1.id, status="completed")
    t4 = Task(title="Обновить зависимости", project_id=p2.id, status="postponed")
    db.add_all([t1, t2, t3, t4])
    db.flush()

    db.add_all([
        TimeLog(task_id=t2.id, duration_minutes=45, comment="Исправил типы SQLAlchemy"),
        TimeLog(task_id=t3.id, duration_minutes=60, comment="Настроил логгер"),
        TimeLog(task_id=t3.id, duration_minutes=30, comment="Добавил ротацию файлов")
    ])
    db.commit()
    print("✅ Тестовая БД успешно заполнена!")
finally:
    db.close()