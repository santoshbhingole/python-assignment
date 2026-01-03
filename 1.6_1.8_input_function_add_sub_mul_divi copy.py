#1.6 use input function and do add, subs, multiplication & division

print ("First number is :")
num1 = input ()

print ("Second number is :")
num2 = input ()

addition =  num1 + num2
print ("Addition of two number is will be string:", addition)
print (type(addition))
#since int is not defined for given input, function will be treated as string

print ("First number is :")
num1 = int (input ())

print ("Second number is :")
num2 = int (input ())

addition =  num1 + num2
print ("addition of two number is :", addition)
print (type(addition))

substraction = num1 - num2
print ("substraction of two number is :", substraction)
print (type(substraction))

multiplication = num1 * num2
print ("multiplication of two number is :", multiplication)
print (type(multiplication))

division = num1 / num2
print ("division of two number is :", division)
print (type(division))

#1.8 predict the output
x = input ("Enter number :")
print ("Your entered number is :", x)
print (type(x))

x = int (input ())
print ("Your entered number is :", x)
print (type(x))