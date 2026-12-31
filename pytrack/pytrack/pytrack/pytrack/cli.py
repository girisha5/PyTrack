from .database import TaskDatabase

PRIORITY_LABELS = {1: "HIGH", 2: "MED", 3: "LOW"}


def print_tasks(db: TaskDatabase) -> None:
    tasks = db.list_tasks()
    if not tasks:
        print("\nNo tasks found.\n")
        return
    print("\nID | Priority | Status  | Title")
    print("-" * 42)
    for t in tasks:
        prio = PRIORITY_LABELS.get(t.priority, str(t.priority))
        print(f"{t.task_id:<2} | {prio:<8} | {t.status:<7} | {t.title}")
    print()


def main() -> None:
    db = TaskDatabase()
    while True:
        print("=== PyTrack CLI ===")
        print("1. Add task")
        print("2. List tasks")
        print("3. Mark task DONE")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Choice: ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            try:
                priority = int(input("Priority (1=High, 2=Med, 3=Low): ").strip() or "2")
                task = db.add_task(title, priority)
                print(f"Added task #{task.task_id}.")
            except ValueError as exc:
                print(f"Error: {exc}")
        elif choice == "2":
            print_tasks(db)
        elif choice == "3":
            try:
                task_id = int(input("Task ID to mark DONE: ").strip())
                if db.update_status(task_id, "DONE"):
                    print("Updated.")
                else:
                    print("Task not found.")
            except ValueError:
                print("Enter a valid numeric ID.")
        elif choice == "4":
            try:
                task_id = int(input("Task ID to delete: ").strip())
                if db.delete_task(task_id):
                    print("Deleted.")
                else:
                    print("Task not found.")
            except ValueError:
                print("Enter a valid numeric ID.")
        elif choice == "5":
            break


if __name__ == "__main__":
    main()
