#ABSTRACTION
class Car:
    def start_engine(self):
        print("Engine Started")
    def accelerate(self):
        print("Car Accelerating")
    def brake(self):
        print("Car stopping")
car = Car()
car.start_engine()
car.accelerate()
car.brake()

#HomeWork
class Phone:
    def call_contact(self,contact_name):
        print(f"Calling {contact_name}...")
    def take_picture(self):
        print("Taking a picture...")
phone = Phone()
phone.call_contact("Manya")
phone.take_picture()