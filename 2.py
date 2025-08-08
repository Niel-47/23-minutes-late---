class A: 
    def __init__(self, a):
        self.a = a
    def __It__(self, other):
        if (self.a<other.a):
            return "Object 1 is less than Object 2"
        else:
            return "Object 1 is greater than Object 2"

ob1 = A(int(input("Enter value for object 1: ")))
ob2 = A(int(input("Enter value for object 2: ")))
print("Passed values are:", ob1.a, "and", ob2.a)
print(ob1 < ob2)

ob3 = A(int(input("Enter value for object 3: ")))
ob4 = A(int(input("Enter value for object 4: ")))
print("Passed values are:", ob3.a, "and", ob4.a)
print(ob3 == ob4)