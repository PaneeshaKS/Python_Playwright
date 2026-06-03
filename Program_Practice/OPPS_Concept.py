""""
class Cat:
    def sound(self):
        print("Cat meowwww.....")
class Dog(Cat):
    def sound(self):
        # super().sound()
        print("Dog Bowwwww.....")

obj = Dog()
obj.sound()
Cat.sound(obj)

"""

class Person:
    def __init__(self, name, age, city, country):
        self.name = name
        self.age = age
        self.city = city
        self.country = country
p1 = Person("Name", 21, "Bengaluru", "India")

print(p1.name, p1.age, p1.city, p1.country)