'''class A:
    a="trying"
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname
        #print("Muthu")
    def display(self):
        print (f"{self.fname} {self.lname} is {self.a}")
sen=A("muthu", "selvi")
sen.display()

#Exercise :1
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def print(self):
        print(f"Age of {self.name} is {self.age}")
obj= student("Nao",21)
obj.print()

#Exercise :2
class Employee_details:
    def __init__(self, employee, salary):
        self.employee=employee
        self.salary=salary
    def display(self):
        print (f"{self.employee} salary is {self.salary}")
obj1= Employee_details ("Muthu", 10000)
obj2= Employee_details ("Ram", 20000)
obj1.display()
obj2.display()'''

#Exercise :3
'''class mobile:
    def __init__(self, brand, price):
        self.brand=brand
        self.price=price
        print("Mobile object created")
        print(f"{self.brand} price is {self.price}")
obj1=mobile("samsung",25000)
obj2=mobile("vivo",35000)'''

#Excersize: 4
'''class employee:
    company= "Accenture"
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
        print(f" {self.company} salary of {self.name} is {self.salary}")
obj1=employee("Muthu", 30000)
obj2=employee("Ram",40000)'''

#Excersize: 5
'''class calculator:
    def __init__(self,a,b):
        self.a=a
        self.b=b
        print(f"sum is {self.a+self.b} ")
        print(f"Product is {self.a * self.b}")
obj1=calculator(10,5)
obj2=calculator(4,3)'''

#Excersize: 6
'''class Bankaccount:
    def __init__(self, name, balance):
        self.name= name
        self.balance=balance
        print(f"{self.name} balance is {self.balance}")
obj1=Bankaccount("muthu",2500)
obj2=Bankaccount("Ram",3000)
obj1.balance=obj1.balance+1500
print (f"updated balance is {obj1.balance}")

#Excersize: 7
class product:
    def __init__(self,name,price,quantity):
        self.name=name
        self.price=price
        self.quantity=quantity
        print(f"Total price of {self.name} is {self.price*self.quantity}")
obj1=product("Pen", 10, 5)

#Excersize: 8
class rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        a=self.length*self.width
        print(a)
    def perimeter(self):
        p=2*(self.length+self.width)
        print(p)
obj1= rectangle(10,2)
obj1.area()
obj1.perimeter()

#Excersize: 9
class grade:
    def __init__(self, name, mark):
        self.name=name
        self.mark=mark
    def calculate(self):
        if self.mark>35:
            print(f"{self.name}is Pass")
        elif self.mark==35:
            print(f"{self.name}is JustPass") 
        else:
            print(f"{self.name}is fail")
obj1= grade("muthu",56)
obj2= grade("ram",35)
obj1.calculate()
obj2.calculate()'''

#Excercise-10
'''class product:
    def __init__(self,name,price):
        self.name=name
        self.price=price
obj1= product ("pen",10)
obj2= product ("book",50)
obj3= product ("bag",100)
products=[obj1,obj2,obj3]

totalprice=0
for i in products:
            print (f"{i.name} is {i.price}")
            totalprice=totalprice+i.price
print(f"Total price is {totalprice}")

#Excercise-11
class numbertable:
    def print_table(self,num):
        for i in range (1,6):
            print (f"{num} * {i}= {num*i}")
obj= numbertable()
obj.print_table(2)
#or
class numbertable:
    def __init__(self,num):
        self.num=num
        for i in range (1,6):
            print (f"{num} * {i}= {num*i}")
obj= numbertable(2)'''


    