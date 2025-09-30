import math
a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

delta = math.pow(b, 2) - (4*a*c)
print("Delta is %s for a: %s, b: %s and c: %s" %(delta, a, b, c))

if(delta>0):
    x1 = ((-b) + (math.sqrt(delta))) / (2*a)
    x2 = ((-b) - (math.sqrt(delta))) / (2*a)
    print(x1, x2)
elif(delta<0):
    print("your equation has not got a real answer")
elif(delta==0):
    x1 = (-b) / (2*a)
    print(x1)