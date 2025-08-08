class circle:
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        print("The area of the Circle is",3.14 * self.radius*self.radius)
    def circumference(self):
        print("The circumference of the Circle is",2 * 3.14 * self.radius)          

c = circle(5)
c.circumference()
c.area()

c2 = circle(10)
c2.circumference()
c2.area()

c3 = circle(15)
c3.circumference()
c3.area()
