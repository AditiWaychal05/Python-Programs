def even():
    no = int(input("Enter the number :"))

    for i in range(1,no+1):
        if(i % 2 == 0):
            print(i)

even()