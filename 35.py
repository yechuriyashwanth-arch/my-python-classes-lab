#1st question
num1=int(input("enter a number"))
num2=int(input("enter second number"))
def num(num1,num2):
    print("mul is :",num1*num2)
num(num1,num2)

#2nd question
num=int(input("enter a number"))
if num %2==0:
    print(f"{num} is even")
else:
    print(f"{num} is odd")
def number(num):
    number(num)

#3rd question
numb=int(input("enter a num"))
def factorial(numb):
    f=1
    for i in range(1,numb+1):
        f*=i
    print(f)
factorial(numb)

#4th question
n1=int(input("enter first number"))
n2=int(input("enter second number"))
n3=int(input("enter third number"))
def largest_of_three(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c
print(largest_of_three(n1,n2,n3))

#5th question
str=input("enter string :")
def reverse_string(s):
    return s [::-1]
print(reverse_string(str))

#6th question
word=input("enter your name :")
def count_vowels(word):
    vowels="aeiouAEIOU"
    count=0
    for char in word:
        if char in vowels:
            count +=1
    return count
print(count_vowels(word))
