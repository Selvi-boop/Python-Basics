"""tasks=[]
while True:
    item= input("Enter your daily task:")
    if item.lower()=='done':
        break
    tasks.append(item)

completed_tasks=[]
incomplete_tasks=[]

for task in tasks:
    status= input(f"Did you complete the task '{task}'? (yes/no):")
    if status.lower() in ['yes','y']:
        completed_tasks.append(task)
    else:
        incomplete_tasks.append(task)


print ("Completed :", completed_tasks)
print ("Incomplete :", incomplete_tasks)

Daily_task= ["Burning hours", "Assigning tasks to team", "learning"]

Completed_tasks= []
Incomplete_tasks=[]

for task in Daily_task:
    status= input(f"Did you complete '{task}'? (yes/no):").lower()
    if status in ['yes', 'y']:
        Completed_tasks.append(task)
    else:
        Incomplete_tasks.append(task)

print("Completed tasks:", Completed_tasks)
print("Incomplete tasks:", Incomplete_tasks)

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b    
def multiply(a, b):
    return a * b        
def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero is not allowed."
option= input("Choose an operation (add, subtract, multiply, divide): ")
num1= float(input("Enter first number: "))
num2= float(input("Enter second number: "))
if option== 'add':
    result= add(num1, num2)
    print(f"The sum of {num1} and {num2} is {result}.")
elif option== 'subtract':
    result= subtract(num1, num2)
    print(f"The difference between {num1} and {num2} is {result}.")     

elif option== 'multiply':
    result= multiply(num1, num2)
    print(f"The product of {num1} and {num2} is {result}.")
elif option== 'divide':
    result= divide(num1, num2)
    print(f"The quotient of {num1} divided by {num2} is {result}.")

else:
    print("Invalid operation selected.")"""

L1 = [1, 2, 2, 3, 2, 3, 4, 5]
L2 = []
for item in L1:
   if item not in L2:
       L2.append(item)
print (f"Unique numbers :{L2}")

# most repititive elemenet:
L1 = [1, 2, 2, 3, 2, 3, 4, 5]
num= {}  
for i in L1:
    if i in num:
        num[i] += 1
    else:
        num[i] = 1

print ("Element frequency:", num)

temp=0
final_result= None
for k, v in num.items():
    if v > temp:
        temp= v
        final_result= k
    print (f"Most repetitive element is: {k} with frequency of {v}")
