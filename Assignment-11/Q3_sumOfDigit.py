def sumofdigit():
    num = int(input("Enter the number:"))
    sum = 0

    while num > 0:
        # 123 > 0
        digit = num % 10
        #     = 123 %10  - 3 rem 
        sum = sum + digit
        #    = 0 + 3
        #      = 3
        num = num // 10
        #   = 123 // 10 - 12.3 - 3 is exculded,then 12 will go to while loop and it iterates the same way until condtion become fails
    print(sum)

sumofdigit()
