#questions
#1st question
import array
num=array.array('i',[1,2,3,4,5,6,7,8])
print(num[0])
print(num[7])

#2nd question
num=array.array('i',[1,2,3,4,5,6,7,8])
print(num[2:5])
#3rd question

num=array.array('i',[1,2,3,4,5,6,7,8])
print(num[-4:])

#4th question
num=array.array('i',[1,2,3,4,5,6,7,8])
print(num[1::2])

#5th question
nums=array.array('i',[5,10,15,20,25,30])
slice_arr=nums[:4]
total=0
for i in slice_arr:
    total+=i
print("slidced array",slice_arr)
print("sum:",total)

#6th question
num=array.array('i',[1,2,3,4,5,6,7,8])
print(num[::-1])
