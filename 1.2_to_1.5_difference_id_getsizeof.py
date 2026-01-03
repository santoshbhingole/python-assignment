import sys

print ("When int a and b is assigned with same value as integer")
#Difference between provided data though enter value is same
a = 10
b = 10
c = 10

print ("Enter value for a is :", a)
print (id(a))
print (sys.getsizeof(a))

print ("Enter value for b is :", b)
print (id(b))
print (sys.getsizeof(b))

print ("Enter value for c is :", c)
print (id(c))
print (sys.getsizeof(c))

print (id(a) == id(b))

#here the unique id(memory location) of 'a' and 'b' remains same until 'b' receives different value
#as value 10 got assigned to some memrory location so it gets assigned to different variable

#b = 30
#print ("Enter value for b is :", b)
#print (id(b))

print ("When list a and b is assigned with first index with same value")
a = [10]
b = [10]

print ("Enter value for a is :", a)
print (id(a))
print ("Enter value for b is :", b)
print (id(b))
#here unique id (memory location) for both array 'a' and 'b' is different

print (id(a) == id(b))

#print ("Enter value for a[0] is :", a[0])
#print ("Enter value for b[0] is :", b[0])