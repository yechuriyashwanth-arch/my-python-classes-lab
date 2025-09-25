for i in range(4):
#    print(i)

#num=7
#print(f"---Multiplication Table For {num}")?
#for i in range(1,11):
#    print(f"{num}x{i}={num*i}")

#for i in range(2,11,2):
#    print(i)

#for i in range(10,1,-1):
#    print(i)

units=int(input("enter units consumed"))
if units<=100:
    print(f"units are :{units}*5",{units*5})#multiplication
elif units<=200:
    print(f"units are :{units}*7",{units*7})#multiplication
else:
    print(f"units are :{units}*10",{units*10})#multiplication