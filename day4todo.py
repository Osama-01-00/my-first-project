tasks = []

def add_task(task):
    tasks.append(task)
    print("Added:", task)

def show_tasks():
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for i, task in enumerate(tasks, 1):
            print(i, "-", task)

def remove_task(index):
    if 0 < index <= len(tasks):
        removed = tasks.pop(index - 1)
        print("Remove:", removed)
    else:
        print("Invalid index")


add_task("Learn python")
add_task("Build a project")
show_tasks()
remove_task(1)
show_tasks()                       