import sys

No1 = int(input("Enter the number:"))

print("user numbner",No1)
print("type of value",type(No1))
print("ID of value",id(No1))  #memory address
print("size of value in bytes",sys.getsizeof(No1)) #need to import sys module which is built in module in python