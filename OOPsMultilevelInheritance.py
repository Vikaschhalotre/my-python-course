class A:
    def displayA(self):
        print("Welcome to Wscubetech A")         #Multilevel inheritance

class B(A):
    def displayB(self):
        print("Welcome to Wscubetech B")    

class C(B):
    def displayC(self):
        print("Welcome to Wscubetech C") 

obj=C()
obj.displayA()
obj.displayB()   
obj.displayC()