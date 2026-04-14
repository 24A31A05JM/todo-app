def show_tasks():
    try:
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()
            if len(tasks) == 0:
                print("No tasks found")
            else:
                print("\nYour Tasks:")
                for i, task in enumerate(tasks, 1):
                    print(f"{i}. {task.strip()}")
    except:
        print("No tasks yet!")

def add_task():
    task = input("Enter task: ")
    with open("tasks.txt", "a") as file:
        file.write(task + "\n")
    print("Task Added!")

def delete_task():
    show_tasks()
    try:
        num = int(input("Enter task number: "))
        with open("tasks.txt", "r") as file:
            tasks = file.readlines()

        if 0 < num <= len(tasks):
            tasks.pop(num - 1)
            with open("tasks.txt", "w") as file:
                file.writelines(tasks)
            print("Task Deleted!")
        else:
            print("Invalid number")
    except:
        print("Error!")

while True:
    print("\n1.Show  2.Add  3.Delete  4.Exit")
    choice = input("Choose: ")

    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        break
    else:
        print("Invalid Choice")