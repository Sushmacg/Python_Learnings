class calculator:
    def __init__(self):
        self.name = "casio"
        self.color = "black"
    def add(self):
        a = 10
        b = 20
        print(a+b)
c = calculator()
print(c.name, c.color)
c.add()