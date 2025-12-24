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

s=""
y=""
while y!= "=":

    c=int(input(" firsn numb:"))
    y=input("+,-,/,*.")

    s=s+str(c)+y


    print(s[0])

r=s[0]
for i in range(1, len(s)):
    if type(s[i])!=int:
        y=s[i]



#    if y=="+":
#        r=sum(c,d)

 #   elif y=="-":
  #      r=min(c,d)

   # elif y=="/":
    #    r=deln(c,d)

    #elif y=="*":
     #   r=ymn(c,d)

#print(r)
