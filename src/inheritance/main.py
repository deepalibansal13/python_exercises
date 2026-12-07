class Animal:

    def __init__(self):
        self.eyes = 2
        self.feet = 4

    def run(self):
        print(" animal is running")


class Fish(Animal):

    def __init__(self):
        super().__init__()
        self.fish_name = "Salmon"

    def moving(self):
        print("Fish is moving in water")

f = Fish()
print(f" number of fish eyes = {f.eyes}")
f.run()
f.moving()