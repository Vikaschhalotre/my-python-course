l=[]
while True:
    c=int(input('''
        1 Push element
        2 Pop elements
        3 Peek elements
        4 Display stack
        5 Exit

     '''))
    if c==1:
        n=input("Enter the value:-")
        l.append(n)
        print(l)
    elif c==2:
        if len(l)==0:
            print("Empty stack")
        else:
         p=l.pop()
         print(p)
         print(l)
    elif c==3:
       if len(l)==0:
          print("Empty Stack")
       else: 
          print("Last Stack value",l[-1])
    elif c==4:
       print("Display Stack",l)
    elif c==5:
       break;   
    else:
       print("Invalid Option..")