import json
def loadData():
    with open("taskmanager.json", "r") as task:
      data = json.load(task)
    return data
def createProject():
    try:
      with open("taskmanager.json", "r") as task:
        data = json.load(task)
    except:
        data=[]
    project = input("Add project Name : ")
    newProject = {
       "Project" : project ,
       "Tasks" : [],
    }
    data.append(newProject)
    with open("taskmanager.json", "w") as task:
       json.dump(data,task , indent = 4)
def readProject():
    with open("taskmanager.json", "r") as task:
      data = json.load(task)
    for i , project in enumerate(data, start= 1):
       print(f"Project {i} : {project["Project"]}")
    return data
def updateProject():
    print("Rename Project")
    data = readProject()
    choice = choice0("Choice : ")
    if 1 <= choice <= len(data):
        newName = input("Enter the new name : ")
        data[choice - 1]["Project"] = newName
        with open("taskmanager.json", "w") as task:
           json.dump(data , task , indent = 4)
def deleteProject():
   print("Delete Project")
   data = readProject()
   choice = choice0("Choice : ")
   if 1 <= choice <= len(data):
        del data[choice -1] 
        with open("taskmanager.json", "w") as task:
           json.dump(data , task , indent = 4)
def createTask():
    print("Add Task")
    data = readProject()
    print("(Enter 0 to return back to menu)")
    choice = int(input("Choose Project : "))

    if 1 <= choice <= len(data):
        taskName = input("Task Name: ")
        priority = input("Priority (High/Medium/Low): ")

        newTask = {
            "Name": taskName,
            "Priority": priority,
            "Status": "Not Completed"
        }

        data[choice - 1]["Tasks"].append(newTask)

        with open("taskmanager.json", "w") as task:
            json.dump(data, task, indent=4)

        print("Task Added!")
    elif choice == 0:
       menu()
def filterByStatus():
   data = loadData()
   print("Show task with status : ")
   print(
      "\t\t1. Completed",
      "\n\t\t2. In progress"
      "\n\t\t3. Not Completed"
   )
   choice= choice0("Choice : ")
   if choice == 1:
    for project in data:
        for task in project["Tasks"]:
           if task["Status"] == "Completed":
              print(task)
   elif choice == 2:
    for project in data:
        for task in project["Tasks"]:
           if task["Status"] == "In progress":
              print(task)
   elif choice == 3:
      for project in data:
        for task in project["Tasks"]:
           if task["Status"] == "Not Completed":
              print(task)
   else : 
      print("Invalid Input!")
         
   
def filterByPriority():
   data = loadData()
   print("Show task with priority : ")
   print(
      "\t\t1. High",
      "\n\t\t2. Medium"
      "\n\t\t3. Low"
   )
   choice= choice0("Choice : ")
   if choice == 1:
    for project in data:
        for task in project["Tasks"]:
           if task["Priority"] == "High":
              print(task)
   elif choice == 2:
    for project in data:
        for task in project["Tasks"]:
           if task["Priority"] == "Medium":
              print(task)
   elif choice == 3:
      for project in data:
        for task in project["Tasks"]:
           if task["Priority"] == "Low":
              print(task)
   else : 
      print("Invalid Input!")
def filterByProject():
   print("\tFilter By project : ")
   data = readProject()
   choice = choice0("Choice : ")
   if data[choice-1]:
     for project in data:
        for task in project["Tasks"]:
            print(task)
def viewTasks():
   data = loadData()
   for projects in data:
      for i ,task in enumerate(projects["Tasks"], start = 1):
         print(f"Task {i} : {task["Name"]}")

def updateName():
   data = loadData()
   print("Rename : ")
   viewTasks()
   print("(Enter 0 to return back to menu)")
   choice = choice0("Choice : ")
   for project in data:
      for task in project["Tasks"]:
        enumerate(task , start=1)
        if 1 <= choice <= len(data):
            newName = input("Enter New name : ")
            task[choice - 1 ]["Name"] = newName
            with open("taskmanager.json" , "w") as task:
                json.dump(data , task , indent = 4)
        elif choice == 0:
           menu()
        else:
            print("Invalid input")
def deleteTask():
    data = loadData()
    print("DELETE : ")
    viewTasks()
    print("(Enter 0 to return back to menu)")
    choice = choice0("Choice : ")

    for project in data:
        if 1 <= choice <= len(project["Tasks"]):
            del project["Tasks"][choice - 1]

            with open("taskmanager.json", "w") as task:
                json.dump(data, task, indent=4)
        elif choice == 0:
           menu()
        else:
            print("Invalid input")

def searchTask(data):
      print("Search Task : ")
      data = loadData()
      taskName = input("Enter the name of the Task : ")
      for project in data:
         for task in project["Tasks"]:
            if task["Name"] == taskName :
               print(task)
               return task
      return None
def updateTaskStatus():
    data = loadData()

    print("Change Task Status : ")
    taskName = input("Enter the name of the Task : ")

    for project in data:
        for task in project["Tasks"]:
            if task["Name"] == taskName:

                print("Change to : ")
                print(
                    "\t1. Completed "
                    "\n\t2. In progress "
                )

                choice = choice0("Choice : ")

                if choice == 1:
                    task["Status"] = "Completed"

                elif choice == 2:
                    task["Status"] = "In progress"

                else:
                    print("Invalid input!")
                    return

                with open("taskmanager.json", "w") as tasks:
                    json.dump(data, tasks, indent=4)

                print("Task updated successfully!")
                return

    print("Task not found!")
def choice0(prompt):
   while True:
      try: 
         choice = int(input(prompt))
         return choice
      except: 
         print("Enter Valid Input!")
         menu()
         
def menu():
    
    print("Task Manager")
    print("\t1.Project",
          "\n\t2.Task")
    choice = choice0("Choice : ")
    if choice == 1:
      print("Project")
      print(
            "\t1. Create Project",
            "\n\t2. Read Projects",
            "\n\t3. Update Project",
            "\n\t4. Delete Project"
            "\n\t5. Back"
      )
      choice1 = choice0("Choice : ")
      if choice1 == 1:
         createProject()
      elif choice1 == 2:
         readProject()
      elif choice1 == 3:
         updateProject()
      elif choice1 == 4:
         deleteProject()
      elif choice1 == 5:
         menu()
      else:
         print("Invalid input!")
         menu()
    elif choice == 2:
        print("TASK")
        print(
          "\t1. Add Task",
          "\n\t2. Filter Task",
          "\n\t3. Rename Task",
          "\n\t4. Delete Task",
          "\n\t5. Search Task",
          "\n\t6. Change Task Status",
          "\n\t7. Back"

          )
        choice2 = choice0("Choice : ")
        if choice2 == 1:
          createTask()
        elif choice2 == 2:
          print("\tFILTER")
          print(
             "\t\t1. Filter task by status",
             "\n\t\t2. Filter task by priority",
             "\n\t\t3. Filter task by project"
             "\n\t\t4. Show all tasks"
             "\n\t\t5. Back"

             )  
              
          choice3 = choice0("Choice : ")
          if choice3 == 1:
             filterByStatus()
          elif choice3 == 2:
             filterByPriority()
          elif choice3 == 3:
             filterByProject()
          elif choice3 == 4:
             viewTasks()
          elif choice3 == 5:
             menu()
          else : 
             print("Invalid input!")
             menu()
        elif choice2 == 3 :
          updateName()
        elif choice2 == 4:
          deleteTask()
        elif choice2 == 5:
           searchTask()
        elif choice2 == 6:
           updateTaskStatus()
        elif choice2 == 7:
           menu()
        else:
           print("Invalid Input!")
           menu()
    else:
       print("Invalid input!")
       menu()
menu()
