course={
    'php':{'duration':'3 Months','fees':15000},
    'java':{'duration':'2 Months','fees':20000},
    'python':{'duration':'2 Months','fees':12000}
}

print(course)
course['java']['fees']=25000
print(course['php']['fees'])

for k,v in course.items():
    print(k,v['duration'],v['fees'])