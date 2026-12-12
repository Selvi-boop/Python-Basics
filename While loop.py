'''i=0
while i<=3:
    print (i, end=" ")
    i+=2'''

# Exercise 1: Print first 10 natural numbers using while loop
'''i=1
while i<=10:
    print (i, end=" ")
    i+=1'''
# Exercise 2: Calculate sum of all numbers from 1 to a given number
'''i=1
num= int(input("enter a value: "))
sum=0
while i<=num:
    sum=sum+i
    i+=1
print (sum)

# Exercise 3: Print multiplication table of a given number
i=1
num=int(input("Enter value= "))
while i<11:
    print(num, "X", i, "=", num*i)
    i+=1 
              
# Exercise 4: Count the total number of digits in a number
i=int(input("Enter num: "))
count =0
while i!=0:
    i=i//10
    count+=1
print(count)'''