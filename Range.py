budget = int(input("enter the budget range"))

if budget >0 and budget <= 10000:
    print("Meet sherubhai")

elif budget > 10000 and budget <= 30000:
    print("you can buy second hand bike")

elif budget > 30000 and budget <= 100000:
    print("you can buy\n 1. TVS\n 2.Splendor\n 3.Scooty")

elif budget > 100000 and budget <= 300000:
    print(" you can buy\n 1.Bullet\n 2.KTM\n 3. MT")

elif budget >= 5000000:
    print("Start Business")

else:
    print("Enter valid number")