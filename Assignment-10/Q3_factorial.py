def factorial():
    no = int(input("Enter the number :"))
    fact = 1

    for i in range(no):
        fact = fact * (i + 1)
    #        = 1  * (0 + 1)
    #        = 1  * (1 + 1)
    #        = 2  * (2 + 1)
    print(fact)
    #      1
    #      2
    #      6

factorial()