class Student:
    grade=5
    print("Adhriti is a student of grade", grade)

ob=Student()

class Vehicle:
    def __init__(self, max_speed, mileague):
        self.max_speed = max_speed
        self.mileague = mileague
ob1 = Vehicle(240, 12)
ob2 = Vehicle(100, 10)
print("Object 1's Speed = ", ob1.max_speed)
print("Object 1's mileague = ", ob1.mileague)
print("Object 2's Speed = ", ob2.max_speed)
print("Object 2's mileague = ", ob2.mileague)

