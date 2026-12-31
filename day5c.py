tasks = []

def add_task(task):
    tasks.append(task)
    print(" Added:", task)

def show_tasks():
    if not tasks:
        print(" No tasks yet.")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

def remove_task(index):
    try:
        removed = tasks.pop(index - 1)
        print(" Removed:", removed)
    except IndexError:
        print(" Invalid index")

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add task")
    print("2. Show tasks")
    print("3. Remove task")
    print("4. Exit")
    
    choice = input("Choose: ")
    
    if choice == "1":
        task = input("Enter task: ")
        add_task(task)
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        show_tasks()
        try:
            idx = int(input("Enter task number to remove: "))
            remove_task(idx)
        except ValueError:
            print(" Please enter a number")
    elif choice == "4":
        print("Goodbye! ")
        break
    else:
        print(" Invalid choice")