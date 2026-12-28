class family:
    def __init__(self,surname):
        self.surname = surname
class Child(family):
    def __init__(self,surname,name):
        super().__init__(surname)
        self.name = name
child = Child("Kumar","Manya")
print(f"{child.name} {child.surname}")

class User:
    def __init__(self,username):
        self.username = username
    def login(self):
        print(f"{self.username} is logged in")
class Admin(User):
    def delete_user(self, username):
        print(f"Admin {self.username} deleted a user {username}")
admin = Admin("Karnataka_admin")
admin.login()
admin.delete_user("user_102")

#HomeWork
class Vehicle:
    def start(self):
        print("Vehicle is starting")
class Bike(Vehicle):
    def ride(self):
        print("I'm riding a bike")
a = Bike()
a.start()
a.ride()