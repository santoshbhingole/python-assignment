#4.2 predict output
b = bytes ([65,66,67])
print (b)
print (type(b))
#b[0] = 97 #this line throw error as items assgined not allowed in bytes
#print (b)

#4.4 bytearray
ba = bytearray ([65,66,67])
print (ba)
print (type(ba))
ba[0] = 97
print (ba)