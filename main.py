class IOSstring():

    def __init__(self):
         self.str1=""



    def getString(self):
        self.str1=input("Enter a string: ")

    def printString(self):
      print("result " + self.str1.upper())




obj=IOSstring()

obj.getString()
obj.printString()