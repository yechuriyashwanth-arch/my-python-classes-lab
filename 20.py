#example of list
fruits=['apple','banana','mango']
print(fruits)
#adding an elenemt
fruits.append('orange')
print(fruits)
#remove an element from list
fruits.remove('banana')
print(fruits)
#changing an element
fruits[1]='grapes'
print(fruits)
fruits=['apple','banana','mango','grapes','orange']
print(fruits[0])
print(fruits[-2])
#sort the list
numbers=[5,7,2,4,1]
numbers.sort()
print(numbers)

item=input("enter the item ")
fruits=['apple','banana','orange','grapes','pineapple']
if item in fruits:
    print("the item is present")
else:
    print("the item is not there")