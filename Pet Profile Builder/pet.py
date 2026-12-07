class Pets:
    def __init__(self, name, character, animal):
        self.name = name
        self.character = character
        self.animal = animal
        print("Name of pet: ", self.name)
        print("Characteristics of pet: ", self.character)
        print("Type of animal: ", self.animal)
ob1 = Pets("Brownie", "Playful", "Dog")
ob2 = Pets("Mimi", "Sleepy", "Cat")
ob3 = Pets("Wrinkle", "Energetic", "Duck")
