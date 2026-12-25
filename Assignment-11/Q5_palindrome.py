def palindrome():
    num = int(input("Enter the number:"))
    original = num
    rev = 0

    while num > 0:
        digit = num % 10
        rev = rev * 10 + digit
        num = num // 10 

    if(original == rev ):
        print("It is palindrome")
    else:
        print("It is not palindrome")

palindrome()