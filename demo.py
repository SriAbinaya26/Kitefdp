name=input("Enter your name: ")
a=10
b=20
print(a|b)
print("hello",name)
print(f"My Name is %s" % name)
print("My Name is {}".format(name))
n=int(input("Enter a number: "))
if(n<=50):
    if(n%2==0):
        print("Even Number")
    else:
        print("Odd Number")
x=100
y=200
z=300
if(x>y and x>z):
    print("X is greater")
elif(y>z):
    print("Y is greater")
else:
    print("Z is greater")