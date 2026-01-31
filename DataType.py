# a=5
# print(a,type(a))
# a=5.6
# print(a,type(a))
# a=1+6j
# print(a,type(a))


# s='Hello@123'
# print(s,type(s))

# s='''
#    Hello
#    Welcome to the world
# '''
# print(s)

# s='10'
# print(s,type(s))

# l=[10,'ws',5.5]                      #list  , isko closebracket se define karte hai , ye mutable hota hai isme change kar sakte haI
# l[2]=10

# print(l,type(l))

t=(10,20,'Hello')                      # Tuple , isko open bracket se define karte hai , ye immutable hota hai isme change nahi kar sakte hai
print(t,type(t))
t=(10)
print(t,type(t))


d={                                    # Dictory(disc) is a mutable datatype , it can be changed,update and so on.... , it can be defined as curly bracket {}.
    'course_name': 'Python',
    'course_duration': '2 Month'
}
print(d['course_name'])                 # use square bracket [] to get some value or name 
print(d,type(d))


# set is a unordered Collection , it has a unique value , it must be immutable , it can be defined as curly bracket {}.
s={10,20,30,10}       # it remove duplicate value
print(s,type(s))
