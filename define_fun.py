#WAP to define a function for sum, difference, multiplication and division
'''def test(a,b):
    print(a+b)
    print(a-b)
    print(a*b)
    print(a/b)
test(12,3)'''
#WAP to print the even number from a range by defining functions
'''def even (first, last):
    for i in range(first, last):
        if i%2==0:
            print(i)
even(1,9)'''
# 1. Write a Python function to find the maximum of three numbers.
'''def max (a,b,c):
    if (a>b) and (a>c):
        print("a is the Max number")
    elif (b>a) and (b>c):
        print("b is the Max number")
    else:
        print("c is the Max number")
max(23,897,3)
# 2. Write a Python function to sum all the numbers in a list.
def sum():
 num=[10,20,30]
 sum=0
 for i in num:
  sum=sum+i
 print(sum)
sum()
# 3. Write a Python function to multiply all the numbers in a list.
def multiply():
 number=[5,2,3]
 mul=1
 for i in number:
   mul=mul*i
 print(mul)
multiply()
# 4. Write a Python function to calculate the factorial of a number (a non-negative integer). 
# The function accepts the number as an argument.
def factorial(n):
 fact=1
 for i in range (1,n+1):
  fact= fact*i   
 print(fact)
factorial(4)'''
# 5. Write a Python program to print the even numbers from a given list.
'''def test(a,b,c,d):
 even=[]
 odd=[]
 number=[a,b,c,d]
 for i in number:
    if i%2==0:
        even.append(i)
    else:
       odd.append(i)   
 print(even)  
test(12,3,34,67)
#or
def test(numbers):
for i in number:
    if i%2==0:
    print(i)
test(23,45,67)'''