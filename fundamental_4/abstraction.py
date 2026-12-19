from abc import ABC , abstractmethod

class animal (ABC):#abstract class
    @abstractmethod
    def make_sound(self):
        pass

class Lion(animal):
    def make_sound(self):
        print("Roar!")

lion=Lion()
lion.make_sound()
