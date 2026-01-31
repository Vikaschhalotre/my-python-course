# An objects variable should not always be directly accessible.
# The methods can ensure the correct values are set. If an incorrect value is set, the method can return an error.

class Student:
    __name="Vikas"
    def __init__(self):
        print(self.__name)
        self.__displayinfo()
    def __displayinfo(self):
        print("Welcome to Wscubetech")


obj=Student()

