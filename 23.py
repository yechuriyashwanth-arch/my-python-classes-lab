
numbers=[1,2,3,4,10,5,8]
for num in numbers:
    if num % 2 ==0:
        print("First even number is found",num)
        break
    print(num)
else:
    print("No even number is found")
    
    for num in range(1,10):
        if num ==5:
            print("the loop will break at 5")
            break
    print("num:",num)
