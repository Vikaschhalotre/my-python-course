# unordered , unindex
# set() | {}
# store unique element
# functions   set() , add() , pop() , remove() , clear() , discard() , update()

s={10,20,30,40}
print(s)

for a in s:
    print(a)
print()

l={10,20,30,40}
s=set(l)

print(s)
print()

s={10,20,30,40,50}
s.remove(20)

print(s)
print()

s={10,20,30,40,50}
s.discard(50)
print(s)
print()

s={10,20,30,40,50}
print(s.pop())
print(s.pop())
print(s)
print()

# s.clear()
# print(s)

s={10,20,30,40,50}
s.add(60)
print(s)
print()

l={10,20,80,90}
s={10,20,30,40,50}

s.update(l)
print(s)
print()

l={10,20,80,90}
s={10,20,30,40,50}

l.update(s)
print(l)

