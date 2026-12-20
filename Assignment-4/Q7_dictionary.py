# duplicate keys are not allowed in dictionary. 
# If we try to create a dictionary with duplicate keys, 
# then the last value for that key will be considered as the value of that key.

d ={
    1 : "One",
    1 : "ONE",
    2 : "TWO"
}
print(d)  # Output: {1: 'ONE', 2: 'TWO'}