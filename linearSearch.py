tup = (1,2,3,4,5,6,7,8,9,10)
key = int(input("Enter a number in the given range [1-10]: "))

i = 0
found = False

while i < len(tup):
    if tup[i] == key:
        found = True
        break
    i += 1

if found:
    print("Key Found!")
else:
    print("Not Found!")
