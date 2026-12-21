#bytes() function is used to convert a list of integers into bytes. 
# Each integer in the list should be in the range of 0 to 255,
#  which corresponds to the ASCII values of characters.
b = bytes([65,66,67]) 
print(b)  #b'ABC'

#b[0] = 97  # This line will raise an error because bytes are immutable
#we cannot change the value of an individual byte in a bytes object.
