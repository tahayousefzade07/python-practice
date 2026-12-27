class animal:
    def __init__(self,name):
        self.name=name
    def speak(self):
        pass

class dog(animal):
    def __init__(self,name):
        super().__init__(name)
    def speak(self):
        print('hup')

class cat(animal):
    def __init__(self,name):
        super().__init__(name)
    def speak(self):
        print('meow')

cat1=cat('pishi')
print(cat1.name)
cat1.speak()