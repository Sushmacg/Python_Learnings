#checking the self keyword and reference variable holds/stores the data in the same address or not.
class Laptop:
    def __init__(self):
        self.brand = "HP"
        self.color = "silver"
    def store(self):
        print("it stores the data")
        print(self.color)
        print(self)
l1 = Laptop()
print(l1.brand)
print(l1.color)
l1.store()
print(l1)
