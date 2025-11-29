
tasks = []

def load_task():
    try:
        file = open("tasks.txt", 'r')
        content = file.readlines()
        file.close()
        for line in content:
            tasks.append(line.strip("\n"))
    except FileNotFoundError:
        open("tasks.txt", "w").close()
        
def save_task():
    with open("tasks.txt", "w") as file:
        for line in tasks:
            file.write(line + "\n")
    
def add_task():
    task = input("Enter task here :").capitalize()
    if task == "":
        print("Task can not be Empty!")
        return
    
    tasks.append(task)
    print("Task Added Successfully!")

def show_task():
    print("\n== Tasks ==")
    if not tasks:
        print("No tasks available.")
    else:
        for i in range(0, len(tasks)):
            print(f"{i+1}. {tasks[i]}")
        
def delete_task():
    task = input("Enter Task :").capitalize()
    if task in tasks:
        tasks.remove(task)
        print(f"Task Removed Sucessfully!")
    else:
        print("Task Not Found!")

    
print("==== To Do App ====")

load_task()

flag = True
while flag == True:
    print("\n== Operations ==")
    print("1. Add Task")
    print("2. Show Task")
    print("3. Delete Task")
    print("4. Exit")

    try:
        operation = int(input("Enter operation number : "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    match(operation):
        case 1:
            add_task()
        case 2:
            show_task()
        case 3:
            delete_task()
        case 4:
            save_task()
            print("Exiting...")
            flag = False
            break
        case _:
            print("Invalid Input!")
