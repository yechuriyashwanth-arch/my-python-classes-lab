marks=10
while marks!=0:
    marks =int(input("enter your marks"))
    if marks>90:
        print("grade A")
    elif marks>70:
        print("grade B")
    elif marks>50:
        print("grade C")
    elif marks>=35:
        print("pass")
    else:
        print("fail")
