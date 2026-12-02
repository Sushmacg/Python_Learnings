class calculator:
    def __init__(self):
        self.name = "casio"
        self.color = "black"
    def add(self):
        a = 10
        b = 20
        return a+b #declaring the return value by "return" keyword
c = calculator()
print(c.name, c.color)
result = c.add #initializing and calling the method by creating the separate var
print(result)