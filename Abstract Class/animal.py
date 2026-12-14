from abc import ABC, abstractmethod
class Animal(ABC):
    @abstractmethod
    def move(self):
        print("All animals can move")
class Human(Animal):
    def move(self):
        print("All humans have two legs as they are born")
class Panda(Animal):
    def move(self):
        print("Pandas have black and white fur.")
class Cat(Animal):
    def move(self):
        print("Cats have four legs.")
ob1 = Human()
ob1.move()
ob2 = Panda()
ob2.move()
ob3 = Cat()
ob3.move()

