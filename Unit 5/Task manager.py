task_list=[]
completed=[]

def add_task():
  task=input("Enter task:")
  task_list.append(task)
  print("Task added!")

def mark_completed():
  print("TO-DO LIST")
  for i in range(len(task_list)):
    print(i+1, task_list[i], end="\n")
  task=int(input("Enter index of completed task:"))
  comp_task=task_list.pop(task-1)
  completed.append(comp_task)
  print("Well done!")

def view_tasks():
  print("TO-DO LIST")
  for i in range(len(task_list)):
    print(i+1, task_list[i], end="\n")

def view_completed():
  print("COMPLETED TASK LIST")
  for i in range(len(completed)):
    print(i+1, completed[i], end="\n")

def remove_task():
  print("TO-DO LIST")
  for i in range(len(task_list)):
    print(i+1, task_list[i], end="\n")
  task=int(input("Enter index of task you want to delete:"))
  task_list.pop(task-1)
  print("Task deleted!")

def reset_manager():
  check=input("Are you sure you want to clear both lists? (y/n)")
  if check.lower()=="y":
    task_list.clear()
    completed.clear()
    print("Manager has been reset!")
  else:
    print("Reset not successful.")

#Example run with output in comments below
add_task()
add_task()
add_task()
add_task()
add_task()
remove_task()
mark_completed()
mark_completed()
view_completed()
reset_manager()
view_tasks()
view_completed()

'''
Enter task:cook
Task added!
Enter task:do dishes
Task added!
Enter task:study
Task added!
Enter task:write code
Task added!
Enter task:clean table
Task added!
TO-DO LIST
1 cook
2 do dishes
3 study
4 write code
5 clean table
Enter index of task you want to delete:2
Task deleted!
TO-DO LIST
1 cook
2 study
3 write code
4 clean table
Enter index of completed task:1
Well done!
TO-DO LIST
1 study
2 write code
3 clean table
Enter index of completed task:2
Well done!
COMPLETED TASK LIST
1 cook
2 write code
Are you sure you want to clear both lists? (y/n)y
Manager has been reset!
TO-DO LIST
COMPLETED TASK LIST


** Process exited - Return Code: 0 **
'''
