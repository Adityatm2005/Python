# 9.Write a Python program using the abc module to define an abstract base class with an abstract method and implement it in a subclass.

from abc import ABC,abstractmethod

class roomspace(ABC):
  @abstractmethod
  def space(self):
    pass
class bhk(roomspace):
  def space(self,a):
    print(f"This has {a} BHK")
class rk(roomspace):
  def space(self,a):
    print(f"This has {a} RK")

rowhouse = bhk()
rowhouse.space(3)
Room = rk()
Room.space(1)