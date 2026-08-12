from abc import ABC, abstractmethod

# ==========================================
# 1. ABSTRACTION
# ==========================================
# By inheriting from ABC (Abstract Base Class), we make 'Animal' an abstract class.
# This hides complexity. You can't create an 'Animal' directly—only specific animals.
class Animal(ABC):
    
    def __init__(self, name):
        # ==========================================
        # 2. ENCAPSULATION
        # ==========================================
        # The double underscore (__) makes these variables "private".
        # Outside code cannot directly change __name or __energy.
        self.__name = name
        self.__energy = 100  
        
    # We provide "getter" and "setter" methods to safely interact with private data.
    def get_name(self):
        return self.__name
        
    def play(self):
        # We strictly control how energy is modified
        if self.__energy >= 10:
            self.__energy -= 10
            print(f"{self.__name} played! Energy dropped to {self.__energy}.")
        else:
            print(f"{self.__name} is too tired to play.")

    # The @abstractmethod decorator forces any child class to create its own 
    # version of this method. We abstract away *how* the sound is made here.
    @abstractmethod
    def make_sound(self):
        pass


# ==========================================
# 3. INHERITANCE
# ==========================================
# Dog and Cat inherit from Animal. They automatically get the __init__, 
# get_name, and play methods without us having to write them again.
class Dog(Animal):
    def make_sound(self):
        return "Woof! Woof!"

class Cat(Animal):
    def make_sound(self):
        return "Meow!"


# ==========================================
# 4. POLYMORPHISM
# ==========================================
# This function doesn't care if the list contains Dogs, Cats, or Birds.
# It just knows they are Animals and calls the same exact method on them,
# trusting that each object will respond in its own unique way.
def animal_chorus(animals):
    for animal in animals:
        print(f"{animal.get_name()} says: {animal.make_sound()}")


# --- Running the code ---
if __name__ == "__main__":
    
    # We create our specific objects
    buddy = Dog("Buddy")
    whiskers = Cat("Whiskers")

    # Encapsulation in action: We can't do `buddy.__energy = 1000000`
    # We have to use the public interface we created:
    buddy.play()  

    # Polymorphism in action: 
    # Putting different objects in a list and treating them identically.
    zoo = [buddy, whiskers]
    
    print("\nStarting the chorus:")
    animal_chorus(zoo)