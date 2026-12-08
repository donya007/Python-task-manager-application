
from app.models import Task


def test_database_insert_and_read(db_session):
    task = Task(
        title="Production Database Testing",
        description="Verify PostgreSQL integration",
        completed=False,
    )

    db_session.add(task)
    db_session.flush()

    saved_task = db_session.query(Task).filter(
        Task.id == task.id
    ).first()

    assert saved_task is not None
    assert saved_task.title == "Production Database Testing"
    assert saved_task.completed is False

