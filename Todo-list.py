TASKS_FILE = "tasks.txt"


def load_tasks():
    tasks = []

    try:
        with open(TASKS_FILE, "r") as file:
            for line in file:
                line = line.strip()

                if line.startswith("[x]"):
                    tasks.append({"name": line[4:], "done": True})
                elif line.startswith("[ ]"):
                    tasks.append({"name": line[4:], "done": False})

    except FileNotFoundError:
        pass

    return tasks


def save_tasks(tasks):
    with open(TASKS_FILE, "w") as file:
        for task in tasks:
            status = "[x]" if task["done"] else "[ ]"
            file.write(f"{status} {task['name']}\n")


def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet.")
        return

    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "Done" if task["done"] else "Not done"
        print(f"{index}. {task['name']} - {status}")


def add_task(tasks):
    task_name = input("Enter task name: ").strip()

    if task_name == "":
        print("Task cannot be empty.")
        return

    tasks.append({"name": task_name, "done": False})
    save_tasks(tasks)
    print("Task added.")


def remove_task(tasks):
    show_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("Enter task number to remove: "))

        if 1 <= number <= len(tasks):
            removed_task = tasks.pop(number - 1)
            save_tasks(tasks)
            print(f"Removed: {removed_task['name']}")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def mark_done(tasks):
    show_tasks(tasks)

    if not tasks:
        return

    try:
        number = int(input("Enter task number to mark as done: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["done"] = True
            save_tasks(tasks)
            print("Task marked as done.")
        else:
            print("Invalid task number.")

    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST APP =====")
        print("1. Show tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Mark task as done")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            mark_done(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid choice. Please choose 1-5.")


main()
