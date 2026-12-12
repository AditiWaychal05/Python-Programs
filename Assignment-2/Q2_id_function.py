# Question 2

a = 10
b = 10

print("Integer:")
print(id(a))
print(id(b))
print(id(a) == id(b))  # True, both refer to the same integer object


a = [10]
b = [10]

print("List:")
print(id(a))
print(id(b))
print(id(a) == id(b))  # False, different list objects