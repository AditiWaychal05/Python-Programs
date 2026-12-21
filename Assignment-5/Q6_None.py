# None is a special constant in Python that represents the absence of a value or a null value.
#  It is an object of its own datatype, the NoneType. 
# It is often used to signify 'nothing' or 'no value here'.

x = None 
print(type(x))  # <class 'NoneType'>
print(x == False)  # False
print(x == 0)  # False
print(x == "")  # False
print(x == None)  # True