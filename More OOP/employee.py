#Write a program to create a class with the named employee and create a constructor and destructor. #Then, write a function to create an object for that class and delete the object. Make sure you call #the function to get everything implemented!
class Employee:
    #Creating constructor
    def __init__(self):
        print("Inside the Constructor!")
    #Creating destructor
    def __del__(self):
        print("Destroy")
ob1 = Employee()
