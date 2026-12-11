#In this assignment, you will build an Account PIN Safety Checker #using Python. You will create private account data, test how private #attributes behave outside the class, update private data safely using #a setter method, and use the __str__ special function to control how #an object is displayed with print().
class Account:
    def __init__(self, name, pin):
        self.name = name
        self.pin = pin
    def status(self):
        print("PIN Saved")
    def check_pin(self, new_pin):
        if new_pin == self.pin:
            print("PIN Matched!")
        else:
            print("PIN not matched!")
    def change_pin(self, new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.pin = new_pin
            print("The new PIN is set!")
        else:
            print("Invalid PIN, Try again!")
ob1 = Account("Adhriti", "1234")
ob1.status()
print(ob1.pin)
ob1.check_pin("1234")
ob1.change_pin("5406")
print(ob1.pin)
            