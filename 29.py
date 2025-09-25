import array
#operations of array ->integer array
numbers=array.array('i',[1,2,3,4,5])
print(numbers)
#float array
floats=array.array('f',[1.1,2.2,3.3])
print(floats)
#accesing elements
nums=array.array('i',[10,20,30,40])
print(nums[0])
print(nums[2])
#slicing arrays
nums=array.array('i',[0,20,30,40,50])
print(nums[1:4])
print(nums[::-1])
#adding elements
nums=array.array('i',[1,2,3])
nums.append(4)
print(nums)