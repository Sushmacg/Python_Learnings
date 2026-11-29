class student:
    def __init__(self):
        self.name = "Sushma"
        self.age = 20
        self.usn = 56 #ct declare 056 coz leading zeros in decimal integer literals are not permitted; use an 0o prefix for octal integers
    def study(self):
        print("Sushma is studying")
s1 = student() #s1 is reference variable
print(s1.name)
print(s1.age)
print(s1.usn)
s1.study()