units = int(input("Enter units consumed: "))
if units <= 100:
    rate = 5
    print(f"Units are: {units} x {rate} = {units * rate}")
elif units <= 200:
    rate = 7
    print(f"Units are: {units} x {rate} = {units * rate}")
else:
    rate = 10
    print(f"Units are: {units} x {rate} = {units * rate}")
    