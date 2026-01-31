# JSON (JavaScript Object Notation)
# it is mainly used for storing and transferring data between the browser and the server
# JSON is text, written with JavaScript object notation
# Python too supports JSON with a built-in package called json.
 

# JSON supports mainly 6 data types:
# String , number, boolean, null, object, array

# In python, JSON exists as a string. For example:
# p = '{"name":"WS","lang":["Python","Java"]}'

import json
d={
    'course_name':'python',
    'fees':15000
}

f=json.dumps(d)

print(type(f))
print(f)