w="Welcome to Wscubetech"
t=len(w)
print(t)
for a in range(t):
    print(w[a])

#w[0]=w
#w[1]=e

print("")

for a in range(t-1,-1,-1):
    print(w[a])
print()


#### without length ####
w="Welcome to Wscubetech"
print(w[-1::-1])
for a in w:
    print(a)
