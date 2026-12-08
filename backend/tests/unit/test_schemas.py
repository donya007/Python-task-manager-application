
import pytest
from pydantic import ValidationError

from app.schemas import TaskCreate


def test_valid_task():
    task = TaskCreate(
        title="Learn Python",
        description="Practice pytest",
    )

    assert task.title == "Learn Python"
    assert task.description == "Practice pytest"


def test_task_without_description():
    task = TaskCreate(title="Learn Docker")

    assert task.title == "Learn Docker"
    assert task.description is None


def test_task_title_is_required():
    with pytest.raises(ValidationError):
        TaskCreate(description="Missing title")

