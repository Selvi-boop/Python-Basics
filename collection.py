
'''a= "Chennai"
b= "5"

print (a+ str(b))
print (a[6])
print(f"I am living in {a} for {b} years")

for i in a:
    print(i, end=" ")

#List 
a= [12,14.9, "Muthu"]
print(a[1])
print (a[2][4])
print(a[0:1])'''

#Sum and Average of All Numbers in a List
'''a=[234,89,7,34,76,3890]
sum=0
count=len(a)
for i in a:
    sum=sum+i
    avg=sum/count
print(sum)
print (avg)
#or
a=[234,89,7,34,76,3890]
count=len(a)
sum= sum(a)
avg=sum/count
print (sum)
print (avg)

#List Manipulation
a=[234,89,7,34,76,3890]
print(a)
a[1]=200
print (a) #changing 2nd element
a.append("600")
print(a) #appending 600
a.insert(2,"300")
print(a) # inserting 300 at index 2
a.remove("600")
print (a) #remvoing element 
a.pop(0)
print (a)''' #remvoing index 0

# Exercise 4. Find Maximum and Minimum from List
'''a=[234,89,7,34,76,3890]
print (min(a))
print (max(a))
# Exercise 5. Calculate the Product of All Element
a=[4,2,3]
element=1
for i in a:
    element=element*i
print(element)
# Exercise 6. Count Even and Odd Numbers
a= [4,2,3,6]
even=[]
odd=[]
for i in a:
    if i%2 ==0:
        even.append(i)
    else:
        odd.append(i)
print (f"Even number count = {len(even)} & Odd number count = {len(odd)}")'''


# Exercise 7. Reverse a List
# Exercise 8. Sort a List of Numbers
# Exercise 9. Create a Copy of a List
# Exercise 10. Combine Two Lists

