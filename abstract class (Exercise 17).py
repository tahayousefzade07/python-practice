from abc import ABC , abstractmethod

class shape(ABC):
    def __init__(self,x):
        self.x=x
    
    @abstractmethod
    def area(self):
        pass

class circle(shape):
    def area(self):
        return 3.14*self.x**2


class rectangle(shape):
    def __init__(self,x,y):
        super().__init__(x)
        self.y=y
    def area(self):
        return self.x*self.y

class square(shape):
    def area(self):
        return self.x**2

print(circle(5).area())
print(rectangle(5,4).area())
print(square(5).area())