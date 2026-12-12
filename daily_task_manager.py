"""
Daily Task Manager
Organize your daily tasks into completed and incomplete categories
"""

def display_tasks(task_list, title):
    """Display tasks in a formatted way"""
    print(f"\n{'='*50}")
    print(f"{title}")
    print(f"{'='*50}")
    if task_list:
        for i, task in enumerate(task_list, 1):
            print(f"{i}. {task}")
    else:
        print("No tasks in this list.")
    print(f"{'='*50}")


def main():
    # Start of the day - Create your checklist
    print("\n🌅 DAILY TASK MANAGER 🌅")
    print("\nLet's create your checklist for today!")
    
    checklist = []
    completed_tasks = []
    incomplete_tasks = []
    
    # Input tasks for the day
    print("\nEnter your tasks (press Enter without typing to finish):")
    task_number = 1
    while True:
        task = input(f"Task {task_number}: ").strip()
        if task == "":
            break
        checklist.append(task)
        task_number += 1
    
    if not checklist:
        print("\n⚠️ No tasks added. Exiting...")
        return
    
    # Display the checklist
    display_tasks(checklist, "📋 YOUR CHECKLIST FOR TODAY")
    
    # End of the day - Review tasks
    print("\n\n🌙 END OF DAY REVIEW 🌙")
    print("\nLet's review which tasks you completed!")
    
    for task in checklist:
        while True:
            response = input(f"\nDid you complete '{task}'? (yes/no): ").strip().lower()
            if response in ['yes', 'y']:
                completed_tasks.append(task)
                print(f"✅ Added to completed tasks!")
                break
            elif response in ['no', 'n']:
                incomplete_tasks.append(task)
                print(f"⏳ Added to incomplete tasks!")
                break
            else:
                print("Please enter 'yes' or 'no'")
    
    # Display final summary
    print("\n\n" + "="*50)
    print("📊 DAILY SUMMARY")
    print("="*50)
    
    display_tasks(completed_tasks, "✅ COMPLETED TASKS")
    display_tasks(incomplete_tasks, "⏳ INCOMPLETE TASKS")
    
    # Statistics
    total_tasks = len(checklist)
    completed_count = len(completed_tasks)
    incomplete_count = len(incomplete_tasks)
    completion_rate = (completed_count / total_tasks * 100) if total_tasks > 0 else 0
    
    print(f"\n📈 STATISTICS")
    print(f"{'='*50}")
    print(f"Total Tasks: {total_tasks}")
    print(f"Completed: {completed_count}")
    print(f"Incomplete: {incomplete_count}")
    print(f"Completion Rate: {completion_rate:.1f}%")
    print(f"{'='*50}")
    
    if completion_rate == 100:
        print("\n🎉 Congratulations! You completed all your tasks today! 🎉")
    elif completion_rate >= 75:
        print("\n👏 Great job! You completed most of your tasks!")
    elif completion_rate >= 50:
        print("\n💪 Good effort! Keep it up tomorrow!")
    else:
        print("\n🔄 Don't worry! Tomorrow is a new day to try again!")


if __name__ == "__main__":
    main()
