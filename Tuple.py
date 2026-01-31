# ordered data type
# ()
# Inmutable
# Tuple Function   min() , max() , count() , index() , sum()

t=(10,20,30,40,50)

for a in t:
    print(a)
print()

m=min(t)
print(m)
print()

m=max(t)
print(m)
print()

c=t.count(30)
print(c)
print()

i=t.index(50)
print(i)
print()

s=sum(t)
print(s)
print()

s=sum(t,10)      # 10 ko add kara
print(s)


