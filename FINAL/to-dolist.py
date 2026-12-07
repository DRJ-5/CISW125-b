import json
import os

def save_tasks(tasks):
    # This saves the current list to the file
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def to_do_list():
    # 1. LOAD THE LIST WHEN THE PROGRAM STARTS
    if os.path.exists("tasks.json"):
        with open("tasks.json", "r") as file:
            tasks = json.load(file)
    else:
        tasks = [] 

    while True:
        #Tasks menu options
        print("-+-+-+-+- To-Do List Manager -+-+-+-+-\n")
        print("1. Add a new task")
        print("2. View all tasks")
        print("3. Delete a task")
        print("4. Exit the program\n")

        ask_user = input("Enter the 'task number' to select task: ")

        #add a new task
        if ask_user == "1":
            enter_task = input("Enter the task: ")
            tasks.append(enter_task)
            save_tasks(tasks) 
            print(f"Task: '{enter_task}' is added successfully.\n")

        #View all tasks
        elif ask_user == "2":
            if not tasks:
                print("Task list is empty.\n")
            else:
                print("Here are the tasks:")
                for number, add_task in enumerate(tasks, 1):
                    print(f"{number}. {add_task}")
                print()

        #Delete a task
        elif ask_user == "3":
            if not tasks:
                print("Task list is empty.\n")
            else:
                print("Here are the tasks available to delete.")
                for number, add_task in enumerate(tasks, 1):
                    print(f"{number}. {add_task}")
                
                try:
                    task_number = int(input("Enter the task number to delete: "))
                   
                    if 1 <= task_number <= len(tasks):
                        deleted_tasks = tasks.pop(task_number - 1)
                        save_tasks(tasks) 
                        print(f"\nTask: '{deleted_tasks}' is deleted successfully.\n")
                    else:
                        print("\nThat task number doesn't exist.\n")
                except ValueError:
                    print("\nPlease enter a valid number.\n")

        #Exit the program
        elif ask_user == "4":
            print("You're exit now.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.\n")

#call the function to start the program            
to_do_list()