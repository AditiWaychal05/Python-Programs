#duplicates are removed and order is not guaranteed
#because sets are unordered collections of unique elements.
#it is unordered because the elements are stored in a hash table, 
# which does not maintain any specific order.

s = {10,20,30,40,10}
print(s)  # {40, 10, 20, 30} - duplicates are removed and order is not guaranteed
print(type(s))  # <class 'set'>