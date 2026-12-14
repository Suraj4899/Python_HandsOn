class Animal:
    def __init__(self,name):
        self.name = name
        self.dog_sound = "Bark"
        self.cat_sound = "Meow"

    #This is instance method
    def dog_sound(self):
        return self.dog_sound
    
    def cat_sound(self):
        return self.cat_sound



a = Animal("Dog")
print(a.dog_sound()) # Accessing instance method 

a = Animal("Cat")
print(a.cat_sound()) # Accessing instance method 

