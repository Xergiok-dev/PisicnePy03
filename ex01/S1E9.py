from abc import ABC, abstractmethod

class Character(ABC):
    """Class init with abstract method"""
    @abstractmethod
    def __init__(self, first_name, is_alive = True):
            self.first_name = first_name
            self.is_alive = is_alive

class Stark(Character):
    """Inerth class form characters"""
    def __init__(self, first_name, is_alive = True):
            super().__init__(first_name, is_alive)
    def die(self):
        self.is_alive = False

Ned = Stark("Ned")
print(Ned.__dict__)
print(Ned.is_alive)
Ned.die()
print(Ned.is_alive)
print(Ned.__doc__)
print(Ned.__init__.__doc__)
print(Ned.die.__doc__)
print("---")
Lyanna = Stark("Lyanna", False)
print(Lyanna.__dict__)