for number in range(1,6):
    if number ==3:
        print("Skipping number 3")
        continue
    print(number)
    
    #skipping -ve numbers
    a=(9,-1,3,-4,5,-6,7,-8)
for number in a:
    if number<0:
        continue
    print(number)