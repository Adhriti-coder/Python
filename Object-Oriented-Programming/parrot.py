class Parrot:
    species = "bird"
    def __init__(self, kind, character):
        self.kind = kind
        self.character = character
ob1 = Parrot("Cockatiels", "Gentle")
ob2 = Parrot("Budgies", "Social")
print("Kind of Parrot 1: ", ob1.kind)
print("Characteristics of Parrot 1: ", ob1.character)
print("Kind of Parrot 2: ", ob2.kind)
print("Characteristics of Parrot 2: ", ob2.character)