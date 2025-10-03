class shape:
    def showName(self,name):
        return "This is a Parent class"
    def Area(self,length,width):
        return self.length*self.width
class square:
   def showName(self):
        return "The shape is square"
   def Area(self,length,width):
       return self.length*self.width
   def dimension(self):
        return "The square has equal sides"
class Triangle:
    def showName(self):
        return "The shape is Triangle"
    def Area(self,base,height):
        self.base = base
        self.height = height
        return 0.5*self.base*self.height
    def dimension(self):
        return "The Triangle has base and height"
s1 = shape()
s2 = square()
s3 = Triangle()
print(s1.showName())
print(s2.showName(),s2.dimension())
print(s3.showName(),s3.dimension())
print("The area of triangle is",s3.Area(5,4))
