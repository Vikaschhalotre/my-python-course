class Demo:
   a=10
   def __init__(self):               #Constructor
      print("Welcome to wscubetech")

   def showvalue(self):               #self ko variable ke sath use  kar sakte hai
      self.c=self.a*self.a
      print(self.c)

   def showvalue1(self):
      print("Welcome to wscubetech")   
      


obj=Demo()
obj.showvalue()
obj.showvalue1()