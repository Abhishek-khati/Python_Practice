class Student:
  def __init__(self,name,marks):
    self.raja=name
    self.baja=marks# to understand the concept of creation of object and attributes  self  
  def avg_cal(self):
    sum=0
    for i in self.baja:
      sum+=i
    print("hi", self.raja,"your average is",round(sum/len(self.baja),2))
s1=Student("tony",[89,99,78])
s1.avg_cal()

#and
class Student:
  def __init__(self,name,marks):
    self.name=name
    self.marks=marks
  def avg_cal(self):
    sum=0
    for i in self.marks:
      sum+=i
    print("hi", self.name,"your average is",round(sum/len(self.marks),2))
s1=Student("tony",[89,99,78])
s1.avg_cal()
