r=0

def sum(a, b):
    return a+b

def min(a,b):
    return a-b

def deln(a,b):
    if b==0:
        print("error")
    else:
        return a/b

def ymn(a,b):
    return a*b


c=int(input(" firsn numb:"))
d=int(input("second numb:"))
y=input("+,-,/,*.")


if y=="+":
    r=sum(c,d)

elif y=="-":
    r=min(c,d)

elif y=="/":
    r=deln(c,d)

elif y=="*":
    r=ymn(c,d)

print(r)
