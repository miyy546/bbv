def sum(a, b):
    return a+b

def min(a,b):
    return a-b

def deln(a,b):
    return a/b

def ymn(a,b):
    return a*b


c=int(input(" firsn numb:"))
d=int(input("second numb:"))
y=input("+,-,/,*.")

if y=="+":
    sum(c,d)

else y=="-":
    min(c,d)

else y=="/":
    del(c,d)

else y=="*":
    ymn(c,d)
