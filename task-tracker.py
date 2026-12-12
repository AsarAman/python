
import uuid
from datetime import datetime

tasks = []


def add_task():
    task_name = input("Enter task name: ").strip()

    if not task_name:
        print("Task name cannot be empty!")
        return

    now = datetime.now()

    tasks.append({
        "id": str(uuid.uuid4()),
        "title": task_name,
        "status": "in-progress",
        "created-at": now,
        "updated-at": now
    })

    print(f"{task_name} created successfully!")


def del_task():
    task_name = input("Enter task name to be deleted: ").strip()

    if not task_name:
        print("Kindly enter name!")
        return

    for task in tasks:
        if task_name == task["title"]:
            tasks.remove(task)
            print(f"{task_name} removed successfully!")
            return

    print(f"No task found named {task_name}")


def update_task():
    task_name = input("Enter task name to be updated: ").strip()

    if not task_name:
        print("Kindly enter name!")
        return

    for task in tasks:
        if task_name == task["title"]:

            new_name = input("Enter new name (press Enter to skip): ").strip()

            if new_name:
                task["title"] = new_name

            print("\nUpdate task status:")
            print("1. Done")
            print("2. Todo")
            print("3. In-progress")
            print("N. No status change")

            update_option = input("Choose an option: ").strip().upper()

            if update_option == "N":
                task["updated-at"] = datetime.now()
                print("Task updated successfully!")
                return

            elif update_option not in ["1", "2", "3"]:
                print("Kindly enter a valid option!")
                return

            elif update_option == "1":
                task["status"] = "Done"

            elif update_option == "2":
                task["status"] = "Todo"

            elif update_option == "3":
                task["status"] = "in-progress"

            task["updated-at"] = datetime.now()

            print("Task updated successfully!")
            return

    print(f"No task found named {task_name}")


def view_tasks():
    if not tasks:
        print("No tasks available!")
        return

    for task in tasks:
        print("\n--------------------")
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Status: {task['status']}")
        print(f"Created: {task['created-at']}")
        print(f"Updated: {task['updated-at']}")


def list_by_status(status):
    if not tasks:
        print("No tasks found")
        return
    else:
        for task in tasks:
            if task["status"] == status:
                print("\n--------------------")
                print(f"ID: {task['id']}")
                print(f"Title: {task['title']}")
                print(f"Status: {task['status']}")
                print(f"Created: {task['created-at']}")
                print(f"Updated: {task['updated-at']}")
                return
        else:
            print("No matching task found!")
            



# Main program

while True:
    print("\n===== TASK MANAGER =====")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Update Task")
    print("4. View Tasks")
    print("5. View Done")
    print("6. in-progress")
    print("7. View Todo")
    print("8. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        add_task()

    elif choice == "2":
        del_task()

    elif choice == "3":
        update_task()

    elif choice == "4":
        view_tasks()

    elif choice == "5":
        list_by_status('done')
    elif choice == "6":
        list_by_status("in-progress")
    elif choice == "7":
        list_by_status("todo")  
    elif choice == "8":
        print("Goodbye")
        break  

    else:
        print("Invalid option! Please choose between 1 and 5.")
