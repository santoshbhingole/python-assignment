#2.2 perdict ouput
lst = [10,20,30]
tple = (10,20,30)

print(lst)
print(tple)

lst[0] = 100
print("Updated list after change in first index:", lst)
tple[0] = 100
print ("Updated tuple after change in first index:", tple) #this line will throw error as tuple are immutable

#2.3 strings are immutable 
s = "python"
print (id(s))
s = s + "3"
print (id(s))