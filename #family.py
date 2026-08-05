#family

class family():
    def __init__(self,height,hair):
        self.height = height
        self.hair = hair

    def traits(self):
        print("Family height is:", self.height)
        print("Family hair color is:",self.hair)

class child(family):
    def __init__(self,name,age,height,hair):
        self.age = age
        self.name = name
        super().__init__(height,hair)

    def traits(self):
        print("Child age is:", self.age)
        print("Child name is:", self.name)
        super().traits()

    def sport(self,sport):
        print(self.name,"loves to play",sport)

kid = child("Ben",14,112,"Beige")

kid.traits()
kid.sport("Football")

if issubclass(child,family) == True:
    print("The child is a subclass of the family")
else:
    print("The child does not belong to the family")
