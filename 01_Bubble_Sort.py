# Sort a list in ascending order without using sort() or sorted().

list = []

for i in range(5):
    num = int(input("Enter the elements: "))
    list.append(num)

print(list)

n = len(list)

for i in range(n):
    for j in range(n - 1):
        if list[j] > list[j+1]:
            temp = list[j]
            list[j] = list[j+1]
            list[j+1] = temp
print(list)




