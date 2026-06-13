from app.storage import load_tasks, save_tasks


def add_task(task):
    tasks = load_tasks()
    tasks.append(task)
    save_tasks(tasks)


def get_tasks():
    return load_tasks()


def delete_task(task_id):
    tasks = load_tasks()

    updated_tasks = [
        task
        for task in tasks
        if task["id"] != task_id
    ]

    save_tasks(updated_tasks)