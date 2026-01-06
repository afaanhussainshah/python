list1=[1,98,3]
list2=[4,8,6]
 
 
for i in range(len(list2)):
     list1.append(list2[i])
list1.sort()
print(list1)