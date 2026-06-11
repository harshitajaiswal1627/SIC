class Dog:
    def __init__(self,name):
        self.name=name
    def bark(self):
        return 'woof woof'
my_dog=Dog('Bingo')
print(f'{my_dog.name} : {my_dog.bark()}')