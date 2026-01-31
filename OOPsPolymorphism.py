# Polymorphism means same function name (but different signature) being uses for different types.

l=[10,20,30,40]
print(len(l))
s="welcome"
print(len(s))

class Ws:
    def displayinfo(self,name=""):         #Overloading
        print("Welcome to Wscubetech"+name)

obj=Ws()
obj.displayinfo()
obj.displayinfo("python")