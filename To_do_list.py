# Simple To-Do List Program

def show_menu():
    print("\n--- TO-DO LIST MENU ---")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Exit")


def main():
    tasks = []  # list to store tasks

    while True:
        show_menu()
        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            task = input("Enter a new task: ")
            tasks.append(task)
            print(f"Task '{task}' added successfully!")

        elif choice == "2":
            if not tasks:
                print("No tasks yet. Add some!")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, start=1):
                    print(f"{i}. {task}")

        elif choice == "3":
            print("Goodbye! Keep coding 🚀")
            break

        else:
            print("Invalid choice, please try again.")


if __name__ == "__main__":
    main()
