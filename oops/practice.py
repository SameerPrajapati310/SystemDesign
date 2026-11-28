# OOPs revision

# Encapsulation, Inheritance, Abstraction and polymorphism

# Encapsilation = Data hiding and allowing behavious how user can see anf modify data.
# Inheritance = Inheriting the parent behaviour to the child class
# polymorphism = Means many, same name different meaning
class Engine:
    def __init__(self):
        self.speed = 10
        self.gear = 0

    def start(self):
        pass

    def increase_speed(self):
        self.speed += 10
        print("Speed increased to", self.speed)

    def increase_speed(self,x):
        self.speed += x
        print("Speed increased to special value", self.speed)


    def change_gear(self):
        self.gear += 1
        print("gear changed t0", self.gear)


    def get_speed(self):
        return self.speed

class PetrolEngine(Engine):
    def __init__(self):
        super().__init__()
        self.tank_level = 0

    def start(self):
        print('Starting with loud noise')

    def fill_tank(self):
        self.tank_level += 100
        print("tank level",self.tank_level)

class Electric(Engine):
    def start(self):
        print('started with low noise')


tata = PetrolEngine()
tesla = Electric()

cars = [tata,tesla]
for cas in cars:
    cas.start()

tata.increase_speed(10)
tata.change_gear()
tata.fill_tank()
tata.increase_speed(1000)


