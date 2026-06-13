a=float(input("Enter the first number: "))
b=float(input("Enter the second number: "))
print("1.addition")
print("2.subtraction")
print("3.multiplication")
print("4.division")
c=int(input("select the operator no."))
if c==1:
    print("the sum is",a+b)
elif c==2:
    print("the difference is",a-b)
elif c==3:
    print("the product is",a*b)
else:
    print("the quotient is",a/b)