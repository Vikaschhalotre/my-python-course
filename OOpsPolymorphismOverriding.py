class Ws:
    def displayinfo(self):
        print("Welcome to Wscubetech")

class IIP(Ws):
    def displayinfo(self):
        print("Welcome to IIP")

obj=IIP()
obj.displayinfo()    




class A:
    def showdata(self):
        print("I am in A class")

class B(A):
    def showdata(self):
        print("I am in B class")

obj = B()
obj.showdata()                