a = int(input("Enter a number: "))
b = int(input("Enter another number: "))
c = int(input("Enter a third number: "))

def great(a , b ,c ):
    if a > b and a > c:
        print("a is greatest")
    else:
        if b > a and b>c:
            print("b is greatest")
        else:
            print("c is greatest")

great(a , b, c)