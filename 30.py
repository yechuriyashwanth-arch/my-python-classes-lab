import array
nums=array.array('i',[1,2,3,4,5])
#insert
nums.insert(0,11)
print(nums)
#remove
nums.remove(2)
print(nums)
#or
del nums[1]
print(nums)
#operations
print(len(nums))
print(sum(nums))
print(max(nums))
print(min(nums))

