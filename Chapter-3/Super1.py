class Animal:
    def Display(self):
        print("Helooo")
class Dog(Animal):
    def Name(self):
        print("Doggg")
        super().Display()
d=Dog()
#d.Display()
d.Name()