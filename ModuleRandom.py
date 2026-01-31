import random
n=random.randint(2,8)           # random no. generate karke deta hai including 2,8 ko bhi
print(n)

n1=random.randrange(2,4)         # random no. generate karke deta hai including 2 par 4 nahi dega mtb last wali nahi dega
print(n1)

l=[10,20,30,40]
lc=random.choice(l)              # choice list main se koi bhi no. return kar sakta hai
print(lc)

r=random.random()               # 0 to 1 ke bich main koi bhi value random de dega 
print(r)
 
l=[10,20,30,40]
random.shuffle(l)               # list ke element ko shuffle kar deta hai

print(l)

u=random.uniform(3,9)          # ye float value deta hai , apne ko parameter pass kar padte haiki kinke bich main chahiye random float value dega 
print(u)