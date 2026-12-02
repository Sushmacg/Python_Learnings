class calculator:
    def __init__(self):
        self.name = "casio"
        self.color = "black"
    def sub(self,a,b): # declaring the parameter inside method
        print(a-b)
c = calculator()
print(c.name, c.color)
a = 5 #declaring the value to the parameter by calling the variable declared inside the method
b = 3
c.sub(a,b)