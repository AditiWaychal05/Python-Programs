def prime():
    no = int(input("Enter the number :"))
    count = 0

    for i in range(1 , no+1):
        if(no % i == 0):
            count = count + 1

    if(count == 2):
        print(no,"Number is Prime")
    else:
        print(no,"Number is not prime")

prime()