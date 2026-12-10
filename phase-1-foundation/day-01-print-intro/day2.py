#LISTS
num1=54
print (num1)
nums=[2,34,5,6,7,7]
print(nums)
print(nums[0])
print(nums[5])
print(nums[1:4])
print(nums[1:])
print(nums[2:4])
names=["dhivya","mohan","kalai"]
print (names)
mix=[1,2,3,"dhivya",4.5]
print(mix)
mix=[names, nums]
print(mix)
print(len(mix))
mix=names+nums
print(mix)
print(len(mix))
nums.append(100)
print(nums)
print(nums.count(7))
nums.insert(3,3000)
print(nums)
nums.remove(7)
print(nums)
nums.pop(3)
print(nums)
del nums[2:3]
print(nums)
print(nums.extend([1000,2000,3000]))
nums[2:4]=[5000,6000]
print(nums)
nums.reverse()
nums.sort()
print(nums)
min(nums)
max(nums)
min(names)
max(names)
sum(nums)
