nums = [1,2,3,4,5]
a= []
k = 3
for x in nums[k:]:
    a.append(x)
for x in nums[:k]:
    a.append(x)

print(a)