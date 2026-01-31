w="Welcome to Wscubetech"
n=w.lower()                     # All character lower
print(n)

u=w.upper()                     # All char UPPER
print(u)

t=w.title()                     # All words ka first word capital rahega 
print(t)

v=w.capitalize()                # paragraph ka first word capital rahega 
print(v)
print()


w="Welcome123"
#print(w.find('z',2))           # find function main agar apan uss char ko find kar rahe hai toh string main nhi hai toh -1 dega

print(w.index('o',3))           # index function main agar apan uss char ko find kar rahe hai toh string main nhi hai toh error dega

print(w.isalpha())              # alphabet ko check karta hai or output true or false deta hai
w="123"
print(w.isdigit())              # digit ko check karta hai or output true or false deta hai

w="welcome123"
print(w.isalnum())              # dono ke combination  ko check karta hai or output true or false deta hai
print(" ")

### Both perform on ASCII value 
a=65
print(chr(a))
a=66
print(chr(a))                  # chr(65)  convert character
a=68
print(chr(a))
a=85
print(chr(a))
print()

h='A'                          # ord(A) convert integer 
print(ord(h))