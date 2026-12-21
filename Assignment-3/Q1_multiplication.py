def multiplication(a, b):
    result = a * b
    return result

def main():
    Value1 = int(input("Enter 1st number:"))
    Value2 = int(input("Enter 2nd number:"))

    sum = multiplication(Value1,Value2)

    print("Multiplication is :", sum)

if __name__ == "__main__":
    main()