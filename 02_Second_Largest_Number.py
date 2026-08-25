# Find the second largest without sorting.

list = []

for i in range(5):
    num = int(input("Enter the elements: "))
    list.append(num)

print(list)

max = list[0]
sec_max = list[0]

for i in list: 
    if i > max: 
        sec_max = max  
        max = i 
    elif i > sec_max and i != max:
        sec_max = i
print("Largest : ",max)
print("Second Largest : ",sec_max)



