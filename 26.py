a=(1,3,5,6,12,55,78,90,15)
for num in a:
    if num % 3 == 0:
        print(" non Multiples of 3 are :")
        continue
    print(num)
#another method
for i in range(1,11):
    if i % 3 ==0:
        continue
    print(i)