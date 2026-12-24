def sum():
    no = int(input("Enter the number :"))
    total = 0  #needs to assign

    for i in range(no):
        total = total + (i+1) 
    print(total)

sum()