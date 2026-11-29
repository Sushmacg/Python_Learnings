class Hero():
    def __init__(self): # instead of self we can use any other word there is no technical answer why?!
        self.name = "Yash"
        self.movie = "KGF"
        self.numOfMovies = 16 # the first word in lowercase(num) starting of next letter should be in uppercase(O,M)
    def act(self):
        print("yahs is the good actor")
h1 = Hero() # h1 is local variable(reference variable) it is not part of type of variable in python
print(h1.name)
print(h1.movie)
print(h1.numOfMovies)
h1.act()