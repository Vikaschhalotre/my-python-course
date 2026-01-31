import datetime

x=datetime.datetime.now()         # Current time current date ke sath return karta hai
print(x)

print(datetime.datetime(2022,10,4))


x=datetime.datetime.now()     
m=x.strftime("%Y")             # 2025    year full version
print(m)

m=x.strftime("%y")             # 25       year short version without century
print(m)

m=x.strftime("%b")             # Aug       Month name full version       
print(m)

m=x.strftime("%B")             # August    Month name full version
print(m)

m=x.strftime("%M")             # 00-59 Minute
print(m)

m=x.strftime("%m")             # month 12 as a number
print(m)

m=x.strftime("%H")              # 00-23 hour
print(m)

m=x.strftime("%I")              # 00-12 hour
print(m)

m=x.strftime("%p")              # AM/PM
print(m)
