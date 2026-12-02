class calculator:
    def __init__(self):
        self.name = "casio"
        self.color = "black"
    def add(self, a,b): #declaring the parameter and value
        #res =a+b
        # return res
        return (a+b) #returning the value
c = calculator()
print(c.name, c.color)
a = 10
b = 20
#out = c.add(a,b)
#print(out)
print(c.add(a,b))

