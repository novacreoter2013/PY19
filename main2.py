L = [1, 2, 3, 4, 5 , 6 ,7 ,8, 9, 10]
print("Original List: ", L)

count = 0

for i in L:
    count += 1

avg =  count / len(L)

print("Sum = :", count)
print("Average = :", avg)

L.sort()
print("Shortest element is:", L[0])

print("Longest element is:", L[-1])