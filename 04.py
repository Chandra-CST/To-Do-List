print("Welcome to the To-Do List App!")

tasks = []  # empty list to store all tasks

while True:
    print("\nWhat would you like to do?")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Remove a task")
    print("4. Exit")

    choice = int(input("Enter your choice (1-4): "))

    if choice == 1:
        task = input("Enter the task: ")
        tasks.append(task)
        print(f"Task '{task}' added!")

    elif choice == 2:
        if not tasks:
            print("No tasks yet.")
        else:
            print("\nYour To-Do List:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")

    elif choice == 3:
        if not tasks:
            print("No tasks to remove.")
        else:
            print("\nYour To-Do List:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            remove = int(input("Enter the task number to remove: "))
            if 1 <= remove <= len(tasks):
                removed = tasks.pop(remove - 1)
                print(f"Task '{removed}' removed!")
            else:
                print("Invalid number!")

    elif choice == 4:
        print("Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
