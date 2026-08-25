# Find the element that appears more than n/2 times.
arr = [2, 2, 1, 1, 1, 2, 2]

freq = {}

for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1

for num in freq:
    if freq[num] > len(arr) / 2:
        print("Majority Element:", num)

