def show_menu():
    print("--- TO-DO LIST MENU ---")
    print(f"1. View tasks\n2. Add a task\n3. Mark task as done\n4. Delete a task\n5. Exit")

def view_tasks(tasks):
    if not tasks:
        print("\nYour to-do list is empty.")
        return

    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        status = "✔" if task["done"] else " "
        print(f"{index}. [{status}] {task['title']}")


def add_task(tasks):
    title = input("Enter the task: ").strip()
    if title:
        tasks.append({"title": title, "done": False})
        print(f"Added: '{title}'")
    else:
        print("Task cannot be empty.")


def mark_done(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("\nEnter task number to mark as done: "))
        if 1 <= task_num <= len(tasks):
            tasks[task_num - 1]["done"] = True
            print(f"Marked '{tasks[task_num - 1]['title']}' as done!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_num = int(input("\nEnter task number to delete: "))
        if 1 <= task_num <= len(tasks):
            removed = tasks.pop(task_num - 1)
            print(f"Deleted: '{removed['title']}'")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")


def main():
    tasks = []

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            mark_done(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1–5.")


if __name__ == "__main__":
    main()
