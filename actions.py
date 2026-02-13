from task_model import Task # استيراد القالب لاستخدامه في الإضافة

def add_task(task_list, stats_dict): 
    name = input("Enter Task Name: ").strip()
    new_task = Task(name)
    task_list.append(new_task)
    stats_dict["total"] += 1
    print(f"Task Added Successfully! Total tasks now: {stats_dict['total']}")

def show_tasks(task_list): 
    if not task_list:
        print("The list is empty!")
    else:
        print("--- Your Current Tasks ---")
        for t in task_list:
            status = "✅" if t.completed else "❌"
            print(f"- {t.name} (Created: {t.created_at}) [{status}]")

def remove_task(task_list, stats_dict):
    rem_task = input("Enter Task Name to remove: ").strip()
    found = False
    for t in task_list:
        if t.name == rem_task:
            if t.completed:
                stats_dict["completed"] -= 1
            task_list.remove(t)
            stats_dict["total"] -= 1
            print("Task Removed Successfully!")
            found = True
            break
    if not found:
        print("Task Not Found")

def completed_task(task_list, stats_dict):
    com_task = input("Enter Completed Task Name: ").strip()
    found = False
    for t in task_list:
        if t.name == com_task:
            found = True 
            if not t.completed: 
                t.completed = True
                stats_dict["completed"] += 1
                print("Status Updated to Completed!")
            else:
                print("Task is already marked as completed!")
            break
    if not found:
        print("Task Not Found")