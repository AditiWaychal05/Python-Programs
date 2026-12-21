#bytearray() function is used to create a mutable sequence of bytes.

ba = bytearray([65,66,67])
ba[0] = 97  # changing the first element to 97 which corresponds to 'a'
print(ba)  # bytearray(b'aBC') 