#declaring same datatype
for i in 1,2,3,4:
    print(i)

#we can declare different DATATYPES
for i in 10,11.5,"Sushma":
    print(i)

#Declaring two strings will be printed line after lin
for i in "sush","sid":
    print(i)

#when we declare single datatype  pvm prints single letter as output
for i in "sush":
    print(i)

#if we want to print letters as words as declared we need to use [end = ""]
for i in "sush":
    print(i,end = "")

#we cannot declrae the single integer in the for list of elemstes it throws error
for i in 10:
    print(i)

#if we want to declare the integers we use range() function.
#range(stop)
#range(start, stop)
#range(start,stop,step)

for i in range(100):
    print(i)

#printing integers from 1 to 100
for i in range(1,100):
    print(i)

#printing integer of ODD numbers
for i in range(1,100,2):
    print(i)

#printing EVEN NUMS
for i in range(2,100,2):
    print(i)