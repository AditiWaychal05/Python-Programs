def print_binary():
    num = int(input("Enter a number: "))

    if num == 0:
        print("Binary equivalent: 0")
    else:
        binary = ""
        while num > 0:
            remainder = num % 2
            binary = str(remainder) + binary
            num = num // 2

        print("Binary equivalent:", binary)

print_binary()
