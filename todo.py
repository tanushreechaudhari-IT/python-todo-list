tasks=[]

def add_task():
    task = input("Enter the task:")
    tasks.append(task)
    print("Task Added successfully!")

def view_task():
    for task in tasks:
        print("-",task)

    if not task:
        print("Task does not found!")
        return
def delete_task():
    task = input("Enter task to delete:")

    if task in tasks:
        tasks.remove(task)
        print("Task deleted!")
    else:
        print("Task not found!")

while True:
    print("---DO TO LIST---\n")
    print("1.Add Task")
    print("2.view task")
    print("3.delete task")
    print("4.Exit")

    choice = input("Enter the choice:")

    if choice=="1":
        add_task()
    elif choice=="2":
        view_task()
    elif choice=="3":
        delete_task()
    elif choice=="4":
        print("Have a nice day!")
        break
    else:
        print("Invalid choice")
        
    
    
    
    
    