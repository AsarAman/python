import uuid
import json


def save_todos():

    with open("json.file", "w", encoding="utf-8") as file:
     json.dump(todos, file, indent = 4)

def load():

    with open("json.file", "r", encoding="utf-8") as file:
     return json.load(file)


todos = []

print("todos", todos)

def create_todo():
    todo = input("Enter your todo: ")

    if not todo:
        print("todo cant be empty")
    else:

       todo_item = {
        "id":str(uuid.uuid4()),
        "title": todo,
        "completed": False,

    }
  

    todos.append(todo_item)
    save_todos()
    print("Todo created successfully!")





def update_todo():
    todo_name = input("enter a todo name to be updated: ")

    for todo in todos:
        if todo_name == todo["title"]:
            new_name = input("enter new name: ")
            todo["title"] = new_name
            print(todos)
            print("todo updated ")
            save_todos()
            break
    else: 
        print(f"no todo found {todo_name}")






def read_todos():
    if not todos:
        print("no todos availabale")
        return

    for todo in todos:
        print(todo["title"], end = " ")
        print(todo["completed"])







def update_com():

    update = input("enter name to be completed: ")

    for todo in todos:
        if update == todo["title"]:
            todo["completed"] = True
            print("print todo updated")
            save_todos()
            break
    else:
      print("no todo found")





def del_todo():
    name = input("enter name of a todo to be dlete: ")

    for todo in todos:
        if name == todo["title"]:
            todos.remove(todo)
            print(f"todo is deleted {input}")
            print(todos)
            save_todos()
            break
    else:
            print(f"no todo found with name {name}")




while True:
    print("Task manger app")
    print("1 to add a todo")
    print("2 to read todos")
    print("3 to update a todo")
    print("4 to completed a todo")
    print("5 to delete a todo")
    print("6 to close the app")

    option= input("Choose an option: ")

    if option == "1":
        create_todo()
    elif option == "2":
        read_todos()
    elif option == "3":
        update_todo()
    elif option == "4":
        update_com()
    elif option == "5":
        del_todo()
    elif option == "6":
        break
    else:
        print("Invalid option")