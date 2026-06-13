from app.models import Task


def test_task_creation():

    task = Task(
        id=1,
        title="Learn Python"
    )

    assert task.id == 1
    assert task.title == "Learn Python"
    assert task.completed == False