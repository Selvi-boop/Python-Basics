"""
Simple Daily Task Manager - Beginner Level
Easy to understand code for organizing daily tasks
"""

# Start of the day - Create your checklist
print("Welcome to Daily Task Manager!")
print("-" * 40)

# Get tasks from user
print("\nEnter your tasks for today:")
print("(Type 'done' when finished adding tasks)")

checklist = []
while True:
    task = input("Add a task: ")
    if task.lower() == "done":
        break
    checklist.append(task)

# Show the checklist
print("\n" + "=" * 40)
print("YOUR CHECKLIST FOR TODAY:")
print("=" * 40)
for i in range(len(checklist)):
    print(f"{i + 1}. {checklist[i]}")
print("=" * 40)

# End of day - Mark tasks as complete or incomplete
completed_tasks = []
incomplete_tasks = []

print("\n\nEnd of Day Review:")
print("-" * 40)

for task in checklist:
    answer = input(f"Did you complete '{task}'? (yes/no): ")
    
    if answer.lower() == "yes":
        completed_tasks.append(task)
    else:
        incomplete_tasks.append(task)

# Show completed tasks
print("\n" + "=" * 40)
print("COMPLETED TASKS:")
print("=" * 40)
if len(completed_tasks) > 0:
    for task in completed_tasks:
        print(f"✓ {task}")
else:
    print("No tasks completed")

# Show incomplete tasks
print("\n" + "=" * 40)
print("INCOMPLETE TASKS:")
print("=" * 40)
if len(incomplete_tasks) > 0:
    for task in incomplete_tasks:
        print(f"✗ {task}")
else:
    print("No incomplete tasks")

# Show summary
print("\n" + "=" * 40)
print("SUMMARY:")
print("=" * 40)
print(f"Total tasks: {len(checklist)}")
print(f"Completed: {len(completed_tasks)}")
print(f"Incomplete: {len(incomplete_tasks)}")
print("=" * 40)

print("\nThank you for using Daily Task Manager!")
