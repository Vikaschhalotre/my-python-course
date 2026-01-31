# del , pop() , remove() , clear() , update , 
# insert() , append() , extend()

l=[20,30,50,60]

# del l[1]
# print(l.pop(1))

# l.remove(60)

# l.clear()

# l[0]=90       #Update

l.insert(0,10)   #Insert

l=[20,30,50,60]
n=[50,70]
l.append(n)      #append mtb aage ki taraf jod dena , pure datatype ko waisa ka waisa pass kar deta hai
print(l)

l=[20,30,50,60]      
n=[50,70]         #extend andar ki value par kaam karta hai 
l.extend(n)
print(l)



