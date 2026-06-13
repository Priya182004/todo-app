from app.models import Task
from app.task_service import add_task, get_tasks, delete_task


while True:

    print("\n===== TO DO APP =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        task_id = int(input("Enter Task ID: "))
        title = input("Enter Task Title: ")

        task = Task(
            id=task_id,
            title=title
        )

        add_task(task.model_dump())

        print("✅ Task Added Successfully")

    elif choice == "2":

        tasks = get_tasks()

        if not tasks:
            print("No Tasks Found")
        else:
            for task in tasks:
                print(task)

    elif choice == "3":

        task_id = int(input("Enter Task ID to Delete: "))

        delete_task(task_id)

        print("✅ Task Deleted Successfully")

    elif choice == "4":

        print("Thank You")
        break

    else:
        print("❌ Invalid Choice")