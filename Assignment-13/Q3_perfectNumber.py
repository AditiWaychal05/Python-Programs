def check_perfect_number():
    num = int(input("Enter a number: "))
    total = 0

    for i in range(1, num):
        if num % i == 0:
            total = total + i

    if num > 0 and total == num:
        print("Perfect Number")
    else:
        print("Not a Perfect Number")

check_perfect_number()
