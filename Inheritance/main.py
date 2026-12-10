#A My Family Trait Tree program that builds a parent class holding shared family traits, a child #class that inherits and adds its own details, overrides a method to show everything together, and #checks the family connection with issubclass().
class FamilyTraits:
    def __init__(self, height, eye_color):
        self.height = height
        self.eye_color = eye_color
    def print_traits(self):
        print("Height : ",self.height)
        print("Eye color : ",self.eye_color)
class Kid(FamilyTraits):
    def __init__(self, name, age, height, eye_color):
        self.name = name
        self.age = age
        super().__init__(height, eye_color)
    def print_traits(self):
        print("Name : ",self.name)
        print("Age : ",self.age)
        super().print_traits()
    def My_hobbies(self,h):
        hobby = h
        print(self.name,"'s hobby is ",hobby)
ob1 = Kid("Adhriti", 11, "140cm", "brown")
ob1.print_traits()
ob1.My_hobbies("Art")