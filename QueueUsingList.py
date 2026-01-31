l=[]
while True:
    c=int(input('''
        1 Push element
        2 Pop First elements
        3 Front elements
        4 Last elements
        5 Display Queue
        6 Exit

     '''))
    if c==1:
        n=input("Enter the value:-")
        l.append(n)
        print(l)
    elif c==2:
        if len(l)==0:
            print("Empty Queue")
        else:
         del l[0]
         print(l)
    elif c==3:
       if len(l)==0:
          print("Empty Queue")
       else: 
          print("First Queue value",l[0])
    elif c==4:
       if len(l)==0:
          print("Empty Queue")
       else: 
          print("Last Queue value",l[-1])
    elif c==5:
       print("Display Queue",l)
    elif c==6:
       break;   
    else:
       print("Invalid Option..")