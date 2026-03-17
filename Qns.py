class Student:
    def __init__(self,math,ps,bs):
        self.math=math
        self.ps=ps
        self.bs=bs
    @property
    def percentage(self):
        return str((self.math+self.ps+self.bs)/3)+ "%"
s1=Student(99,96,100)
print(s1.percentage)
s1.math=50
print(s1.percentage)
        