class Cat:
    def __init__(self,name,color):
        self.name=name
        self.color=color
    def __str__(self):
        return 'Cat (name='+self.name+', color='+self.color+')'
nabi=Cat('nabi','black')
nero=Cat('nero','white')
print(nabi)
print(nero)