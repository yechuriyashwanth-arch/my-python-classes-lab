def greet():
    print("welcome to python functions !")
greet()
    #passing parameter and arguments
def greet_user(name):
    print("hello,",name)
#calling
greet_user("hero")
#positional argument
def add(a,b):
    print("Sum is :",a+b)
add(5,10)
#key word argument
def introduce(name,age):
    print(f"my name is {name} and  i am {age} years old .")
introduce(age=17,name="Yashwanth")
#default argument
def greet(name="Guest"):
    print("hello,",name)
greet()
greet("Yash")

