nums = [0,0,1,1,1,2,2,3,3,4]

unique = []
count =0
for num in nums:
    if num not in unique:
        unique.append(num)
        count +=1

unique1 =sorted(unique)
print(unique1) 