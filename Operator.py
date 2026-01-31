# Arithmetic Operator

print("Arithmetic Operator")
a=10
b=20

print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(b%3)

print(5**2)  #5*5
print(5**3)  #5*5*5
print(10//3)
print(16//3)
print(18//3)


# Assignment Operator
print("Assignment Operator")
x=5
print(x)

x=x+5
print(x)

x+=5
print(x)

x=x-5
print(x)

x-=5
print(x)


# Comparison Operator
print("Comparison operator")
x=10
y=20
print(x==y)

print(x!=y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)

# Logical Operator
print("Logical Operator")
x=10
y=20

print(x==10 and x<y and x==y)
print(x!=10 or x<y or x==y)
print(not x!=10)

# Membership Operator
print("Membership Operator")
string1="Hello"
print('H'in string1)

l=[10,20,30,40]
print(50 not in l)

# Identity Operators
print("Identity Operator")

x=10
y=10
print(x is  y,x==y)
print(x is not y,x!=y)

#Bitwise Operator
print("Bitwise Operator")
x=10
y=8
print(bin(x))
print(bin(y))
print(x&y,bin(x&y))    #And
print(x|y,bin(x|y))    #OR
print(x^y,bin(x^y))    #XOR

