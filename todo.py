
tasks = []


def add_task():
  title = input("Enter task title: ").strip()
  if not title:
    print("Task title cannot be empty.")
    return

  description = input("Enter task description: ").strip()

  task = {"title": title, "description": description, "completed": False}
  tasks.append(task)
  print(f"Task '{title}' added successfully!")


def view_tasks(pending=False):
  
  if not tasks:
    print("No tasks available.")
    return

  found = False
  print("\n--- Task List ---")
  for index, task in enumerate(tasks, start=1):
   
    if pending and task["completed"]:
      continue

    found = True
    status = "Completed" if task["completed"] else "Pending"
    print(f"{index}. [{status}] {task['title']} - {task['description']}")

  if not found and pending:
    print("No pending tasks! Everything is completed.")


def update_task():
  
  view_tasks()
  if not tasks:
    return

  try:
    task_num = int(input("\nEnter the task number to update: "))
    if 1 <= task_num <= len(tasks):
      task = tasks[task_num - 1]
      print(
          
      )

      new_title = input(f"New title ({task['title']}): ").strip()
      new_desc = input(f"New description ({task['description']}): ").strip()

      if new_title:
        task["title"] = new_title
      if new_desc:
        task["description"] = new_desc

      print("Task updated successfully!")
    else:
      print("Invalid task number.")
  except ValueError:
    print("Please enter a valid number.")


def mark_completed():
  
  view_tasks()
  if not tasks:
    return

  try:
    task_num = int(input("\nEnter the task number to mark as completed: "))
    if 1 <= task_num <= len(tasks):
      tasks[task_num - 1]["completed"] = True
      print(f"Task '{tasks[task_num - 1]['title']}' marked as completed!")
    else:
      print("Invalid task number.")
  except ValueError:
    print("Please enter a valid number.")


def delete_task():
 
  view_tasks()
  if not tasks:
    return

  try:
    task_num = int(input("\nEnter the task number to delete: "))
    if 1 <= task_num <= len(tasks):
      removed_task = tasks.pop(task_num - 1)
      print(f"Task '{removed_task['title']}' deleted successfully!")
    else:
      print("Invalid task number.")
  except ValueError:
    print("Please enter a valid number.")


def main():
  
  while True:
    print("\n=== TODO APPLICATION MENU ===")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. View Pending Tasks")
    print("4. Update Task")
    print("5. Mark Task as Completed")
    print("6. Delete Task")
    print("7. Exit")

    choice = input("Choose an option 1-7: ").strip()

    if choice == "1":
      add_task()
    elif choice == "2":
      view_tasks(pending=False)
    elif choice == "3":
      view_tasks(pending=True)
    elif choice == "4":
      update_task()
    elif choice == "5":
      mark_completed()
    elif choice == "6":
      delete_task()
    elif choice == "7":
      print("Exit TODO Application.")
      break
    else:
      print("Invalid choice. Please select valid option.")


if __name__ == "__main__":
  main()
