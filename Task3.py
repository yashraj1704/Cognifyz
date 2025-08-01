tasks = []
next_id = 1

def create_task():
    global next_id
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    task = {"id": next_id, "title": title, "description": description}
    tasks.append(task)
    next_id += 1
    print(" Task created successfully!\n")

def read_tasks():
    if not tasks:
        print("No tasks found.\n")
        return
    print("\n Task List:")
    for task in tasks:
        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print("-" * 30)

def update_task():
    try:
        task_id = int(input("Enter task ID to update: "))
        for task in tasks:
            if task["id"] == task_id:
                task["title"] = input("Enter new title: ")
                task["description"] = input("Enter new description: ")
                print(" Task updated successfully!\n")
                return
        print(" Task not found.\n")
    except ValueError:
        print(" Please enter a valid ID.\n")

def delete_task():
    try:
        task_id = int(input("Enter task ID to delete: "))
        for task in tasks:
            if task["id"] == task_id:
                tasks.remove(task)
                print(" Task deleted successfully!\n")
                return
        print(" Task not found.\n")
    except ValueError:
        print(" Please enter a valid ID.\n")

def main():
    while True:
        print("=== Task Manager ===")
        print("1. Create Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            create_task()
        elif choice == '2':
            read_tasks()
        elif choice == '3':
            update_task()
        elif choice == '4':
            delete_task()
        elif choice == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.\n")

if __name__ == "__main__":
    main()