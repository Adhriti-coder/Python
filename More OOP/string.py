#Write a program to create a class IOString which consists of a #constructor that gives a default value to variable str1. Next up #create a method that gets a string as input from the user. Create #another method that will print the string in the upper case. Next up #create an object and call methods to get everything implemented.
class IOString:
    def __init__(self, str1="adhriti"):
        self.str1 = str1
    def input_str(self):
        self.str1 = input("Enter a string: ")
    def print_str(self):
        self.str1 = self.str1.upper()
        print("Result = ",self.str1)
ob1 = IOString()
ob1.input_str()
ob1.print_str()
    


