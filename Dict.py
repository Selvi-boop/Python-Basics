'''a={"name":"selvi","age":30}
print(a["name"]) #printing of value
a["Location"]="Chennai"
print(a) #adding new key value
del a["age"]
print(a) #removing key value
print(len(a))
a["name"]="Muthuselvi"
print(a)#changing value

# Exercise 3: Dictionary from Two Lists
key=["name","place","Age"]
value=["selvi","chennai",30]
dict={name:age for name , age in zip(key,value)}
print(dict)
# Exercise 4: Clear Dictionary
a={"name": "selvi", "age": 35}
a.clear()
print(a)
# Exercise 5: Merge Dictionaries
a={"name": "selvi", "age": 30}
b={"place": "chennai", "occupation": "IT"}
c={**a,**b}
print(c)
# Exercise 6: Access Nested Dictionary
Nes_dict={"person1": {"name": "selvi", "age": 30,"place": "chennai"},
          "person2": {"name": "muthu", "age": 33,"place": "kovai"} }
print(Nes_dict["person2"])
# Exercise 7: Access ‘history’ Key From a Nested Dictionary
print(Nes_dict["person1"]["age"])
# Exercise 8: Initialize Dictionary with Default Values
subject=["English","Maths","Science"]
marks=40
a=dict.fromkeys(subject,marks)
print(a)
# Exercise 9: Rename a Key of Dictionary
a={"name": "selvi", "age": 30}
a["fname"]=a.pop("name")
print(a)
# Exercise 10: Delete a List of Keys
a={"name": "selvi", "age": 30, "place": "chennai", "occupation": "IT"}
list=["age","occupation"]
for i in list:
    a.pop(i)
print(a)'''


