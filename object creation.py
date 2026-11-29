#Basic object creation of program
class Fan:
    def __init__(self):
        self.brand = "usha"
        self.cost = 2000
        self.color = "black"
        self.wings = 3
    def on(self):
        print("Fan is ON")
    def rotate(self):
        print("Fan is ROTATING")
    def off(self):
        print("Fan is OFF")
f1 = Fan()
print(f1.brand)
print(f1.cost)
print(f1.color)
print(f1.wings)
f1.on()
f1.rotate()
f1.off()