#class creation
class Person:
    #created init function
    def __init__(self,name,age):
        self.name = name
        self.age = age
        #created display function
    def display(self):
        print("Name of the person is",self.name)
        print("Age of the person",self.age)
#objects are created p1, p2, p3, p4
p1=Person(name="Mathew",age=45)
p2=Person(name="Mary",age=65)
p3=Person(name="Mili",age=16)
p4=Person(name="Mat",age=23)
#printing the name and age of different objects
p1.display()
p2.display()
p3.display()
p4.display()

