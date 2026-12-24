def divisible():
    no1 = int(input("Enter the number :"))

    if(no1 % 3 == 0 and no1 % 5 == 0):
        print(no1,"is divisible by 3 and 5")
    else:
        print("not divisible")

divisible()