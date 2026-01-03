#3.3 strings are immutable 
s = "python"
print ("Entered string is :",s)
print (id(s))
#s[3] = "d" #'str' object does not support item assignment
print(s[3]) #output will be h if commented above line
s = s + "3"
print (id(s))
print ("Updated string is :",s)

#3.7 predict output

d = {1: "One", 1: "ONE", 2: "TWO", 2: "FIVE", 2:"SEVEN"}
print (d)
print (type(d))

#predict output
r = range(10)
print (r) #this will start from 0 and ends (10-1) i.e. 9
print(type(r))
print (list(r)) # output will be 0,1,2,3,4,5,6,7,8,9

#3.10 predict output
r = range (1,10)
print (r) #this will print list where number start from 1 and ends (10-1) i.e. 9
print (type(r))
print(list(r)) #output will be 1,2,3,4,5,6,7,8,9 as its stated numbering will start from 1

r = range (1,10,2)
print (r)  
print (type(r))
print(list(r)) #output will be 1,3,5,7,9 (should ends prior 10-1)