class student:
    def __init__(self,name,marks):               #mini project
        self.name=name
        self.marks=marks
    def result(self):
        return "pass" if self.marks>40 else "fail"
s1=student("sushanth",35)
print(s1.result())