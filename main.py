from task_model import Task
from actions import add_task, show_tasks, remove_task, completed_task


tasks = []
stats = {"total": 0, "completed": 0} 

try:
    with open("tdl.txt", "r") as f:
        for line in f:
            line = line.strip()
            data = line.split("|") 
            old_task = Task(data[0])
            old_task.completed = data[1] == "True"
            old_task.created_at = data[2]
            tasks.append(old_task)
            
            # --- التحديث الذكي للقاموس عند التحميل ---
            stats["total"] += 1 # نزيد الإجمالي لكل سطر في الملف
            if old_task.completed: # إذا كانت المهمة في الملف مكتملة
                stats["completed"] += 1
                
    print(f"Data Loaded! Total: {stats['total']}, Completed: {stats['completed']}")
except FileNotFoundError:
    print("No previous data found, starting fresh.")



# --- البرنامج الرئيسي (Main Loop) ---
while True:
    print("\n--- TO-DO LIST SYSTEM ---")
    order = input("1.Add | 2.Show | 3.Remove | 4.Complete | 5.Save | 6.Exit\nChoose: ").strip()

    if order == "1":
        add_task(tasks, stats) # نمرر القائمة الحقيقية للدالة
        #stats ضفنا القاموس
    elif order == "2":
        show_tasks(tasks)
    elif order == "3":
        remove_task(tasks, stats)
    elif order == "4":
        completed_task(tasks, stats) #stats ضفنا القاموس
    elif order == "5":
        save_tasks(tasks)
    elif order == "6":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice, please try again.")