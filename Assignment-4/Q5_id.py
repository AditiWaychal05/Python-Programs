s = "Python"
print(id(s))

s = s + " Programming"
print(id(s))  # id of s changes after concatenation

# both id fuc gets different values 