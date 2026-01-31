# get() , keys() , values() , items() , del , pop() , dict() , update() , clear()

d={
    'course':'Python',
    'Fees':8000,
    'Duration':'2Month'
}

c=d.get('course')
c1=d['course']
print(c)
print()

for a in d.keys():
   print(a)
print()

for a in d.values():
    print(a)
print()

for a,b in d.items():
    print(a,b)
print()

del d['Fees']
print(d)
print()

print(d.pop('Duration'))
print(d)
print()

d=dict(name='python',fees=8000)
print(d)
print()

d.update({'fees':10000})
print(d)
print()

# d.clear()
# print(d)
# print()

d['Duration']='2Months'
print(d)

d['desc']="This is Python"
print(d)

d['Fees']=10000
print(d)

d['Fees']=15000
print(d)