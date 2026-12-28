class Animal:
    def make_sound(self):
        pass
class Dog(Animal):
    def make_sound(self):
        print("Bark")
class Cat(Animal):
    def make_sound(self):
        print("Meow")
animals = [Dog(),Cat()]
for animal in animals:
    animal.make_sound()

class Notification:
    def send(self):
        pass
class EmailNotification(Notification):
    def send(self):
        print("Sending Email")
class SMSNotification(Notification):
    def send(self):
        print("Sending SMS")
Notifications = [EmailNotification(),SMSNotification()]
for notification in Notifications:
    notification.send()

#HomeWork
class Shape:
    def calculate_area(self):
        pass
class Circle(Shape):
    def __init__(self,radius):
        self.radius = radius
    def calculate_area(self):
        return 3.14 * self.radius * self.radius
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length
        self.width = width
    def calculate_area(self):
        return self.length * self.width
shapes = [Circle(5),Rectangle(4,6)]
for shape in shapes:
    print("Area:", shape.calculate_area())