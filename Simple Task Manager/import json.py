import json
import os


# Node class
class Node:
    def __init__(self, task_id, title, completed=False):
        self.task_id = task_id
        self.title = title
        self.completed = completed
        self.next = None


# Linked List class
class TaskManager:
    def __init__(self):
        self.head = None
        self.next_id = 1
        self.load_tasks()

    # Add task
    def add_task(self, title):
        new_node = Node(self.next_id, title)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

        self.next_id += 1
        self.save_tasks()
        print("Task added successfully!")

    # Display tasks
    def display_tasks(self):
        if self.head is None:
            print("No tasks available.")
            return

        current = self.head
        print("\n------ YOUR TASKS ------")

        while current:
            status = "Completed" if current.completed else "Pending"
            print(f"{current.task_id}. {current.title} [{status}]")
            current = current.next

    # Search task
    def search_task(self, task_id):
        current = self.head

        while current:
            if current.task_id == task_id:
                return current
            current = current.next

        return None

    # Update task
    def update_task(self, task_id, new_title):
        task = self.search_task(task_id)

        if task:
            task.title = new_title
            self.save_tasks()
            print("Task updated successfully!")
        else:
            print("Task not found.")

    # Complete task
    def complete_task(self, task_id):
        task = self.search_task(task_id)

        if task:
            task.completed = True
            self.save_tasks()
            print("Task marked as completed!")
        else:
            print("Task not found.")

    # Delete task
    def delete_task(self, task_id):
        current = self.head
        previous = None

        while current:
            if current.task_id == task_id:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                self.save_tasks()
                print("Task deleted successfully!")
                return

            previous = current
            current = current.next

        print("Task not found.")

    # Save tasks
    def save_tasks(self):
        tasks = []
        current = self.head

        while current:
            tasks.append({
                "id": current.task_id,
                "title": current.title,
                "completed": current.completed
            })
            current = current.next

        with open("tasks.json", "w") as file:
            json.dump(tasks, file, indent=4)

    # Load tasks
    def load_tasks(self):
        if not os.path.exists("tasks.json"):
            return

        try:
            with open("tasks.json", "r") as file:
                tasks = json.load(file)

            for task in tasks:
                new_node = Node(
                    task["id"],
                    task["title"],
                    task["completed"]
                )

                if self.head is None:
                    self.head = new_node
                else:
                    current = self.head
                    while current.next:
                        current = current.next
                    current.next = new_node

                self.next_id = max(self.next_id, task["id"] + 1)

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Warning: Could not load saved tasks.")


# Main program
def main():
    manager = TaskManager()

    while True:
        print("\n================================")
        print("      SIMPLE TASK MANAGER")
        print("================================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Complete Task")
        print("6. Search Task")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            title = input("Enter task name: ").strip()
            if title:
                manager.add_task(title)
            else:
                print("Task name cannot be empty.")

        elif choice == "2":
            manager.display_tasks()

        elif choice == "3":
            try:
                task_id = int(input("Enter task ID: "))
                new_title = input("Enter new task name: ").strip()
                if new_title:
                    manager.update_task(task_id, new_title)
                else:
                    print("Task name cannot be empty.")
            except ValueError:
                print("Please enter a valid ID.")

        elif choice == "4":
            try:
                task_id = int(input("Enter task ID: "))
                manager.delete_task(task_id)
            except ValueError:
                print("Please enter a valid ID.")

        elif choice == "5":
            try:
                task_id = int(input("Enter task ID: "))
                manager.complete_task(task_id)
            except ValueError:
                print("Please enter a valid ID.")

        elif choice == "6":
            try:
                task_id = int(input("Enter task ID: "))
                task = manager.search_task(task_id)

                if task:
                    print("Found:", task.title)
                else:
                    print("Task not found.")
            except ValueError:
                print("Please enter a valid ID.")

        elif choice == "7":
            manager.save_tasks()
            print("Thank you for using Task Manager!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()