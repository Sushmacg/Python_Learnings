class heroine:
    def __init__(self):
        self.name = "sush"
        self.movie = "yes"
    def act(self):
        print("she is good at it!")
h1 = heroine()
print(h1.name)
print(h1.movie)
h1.act()
h1.age = 20 # adding the variable and the value
print(h1.age)
h1.movie = "NO" # modifing the existing varibale with new value
print(h1.movie)
del h1.age  #deleting the variable
print(h1.age)