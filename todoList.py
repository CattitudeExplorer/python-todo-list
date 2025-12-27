tasks = []

def addTask():
    enteredTask = input("Please enter your task: ")
    tasks.append(enteredTask)

def listTasks():
    if tasks:
        print("Those are the current tasks in the list: ")
        print(tasks)
    else:
        print("No task exists yet!")

def deleteTask():
    selectedTask = input("Please enter the task you want to delete: ")
    if len(tasks) == 0:
        print("The list is empty!")
    elif selectedTask in tasks:
        tasks.remove(selectedTask)
        print(f"Task '{selectedTask}' was deleted from the list!") 
    else:
        print(f"Task '{selectedTask}' does not exist in the list")
        

print("To do list app")

while True:
    print("\n Please select one of the following options: ")
    print("1. List tasks")
    print("2. Add tasks")
    print("3. Delete tasks")
    print("4. Quit")

    choice = input("Please enter your option: ")

    if(choice == "1"):
        listTasks()
    elif(choice == "2"):
        addTask()
    elif(choice == "3"):
        deleteTask()
    elif(choice == "4"):
        break

print("You quit the menu!")
