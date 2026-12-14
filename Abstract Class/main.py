from abc import ABC, abstractmethod
class Abstract(ABC):
    def print(self, x):
        self.x = x 
        print("The passed value is ",self.x)
    @abstractmethod
    def task(self):
        print("We are in the abstract class's abstract method")
class Child(Abstract):
    def task(self):
        print("I'm inside the child class's task method")
        
ob1 = Child()
ob1.print(10)
ob1.task()


