'''class student:
    a="selvi" 
class subject(student):
    b="English"
class mark(subject):
    c= 97
obj=mark()
print(obj.a)
print(obj.b)
print(obj.c)'''
#inheritance
'''class animal:
    def speak(self):
        print("animal speaks")
class Dog(animal):
    def bark(self):
        print("Dog barks")
Dog=Dog()
Dog.speak()
Dog.bark()'''

#Polymorphism 
'''class student:
    def name (self):
        print("muthu")
class subject:
    def name (self):
        print("english")
obj= [student(), subject()]
for i in obj:
    i.name()'''

#abstraction
'''from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        print ("Mew")
obj=Dog()
obj.speak()'''

