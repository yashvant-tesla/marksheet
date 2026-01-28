
class mark:
    def __init__(self):
        self.mk=[]
    def info(self):
        self.name=input("Enter name:")
        self.roll=int(input("Enter roll no:"))
    def sub(self):
        for i in range(6):
            m=int(input(f"Enter marks:{i+1}: "))
            self.mk.append(m)
    def display(self):
        print("Name:",self.name)
        print("Roll No:",self.roll)
        print("Marks:",self.mk)
        total=sum(self.mk)
        print("Total Marks:",total)
        avg=total/6
        print("Average Marks:",avg)
obj=mark()
obj.info()
obj.sub()
obj.display()