from abc import ABC, abstractmethod

class Animal(ABC):

    def move(self):
        pass

class Human(Animal):

    def move(self):
        print("I can stand on 2 legs and walk")

class Immortal_Jellyfish(Animal):
    def move(self):
        print("I can survive and i am made out of water")

class Otter(Animal):
    def move(self):
        print("I can swim and walk on land")

class Snake(Animal):
    def move(self):
        print("I can slither and crawl")
class Saltwater_Crocodile(Animal):
    def move(self):
        print("I can swim and walk on land and i have a bite force if roughly 3700 pounds per square inch")


R = Human()
R.move()

J = Immortal_Jellyfish()
J.move()

O = Otter()
O.move()

S = Snake()
S.move()

C = Saltwater_Crocodile()
C.move()                     