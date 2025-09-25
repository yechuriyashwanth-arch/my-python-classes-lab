#Example 1
try:
    x=10/0
except  ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("program ended")

#Example 2
try:
    num=int("abc")
    result=10/0
except ValueError:
    print("invalid number")
except ZeroDivisionError:
    print("cannot divide by zero")
finally:
    print("done")

#Example 3
try:
    f=open("data.txt")
except Exception as e:
    print("Error:",e)
finally:
    print("File handling attempted")
