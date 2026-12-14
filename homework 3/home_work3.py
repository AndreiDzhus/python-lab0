lengths=[10, 15, 20]
k=5
left=1
right=max(lengths)
best_length=0
while left<=right:
    middle=(left + right) // 2
    pieces=0
    for length in lengths:
        pieces+=length // middle
    if pieces>=k:
        best_length=middle
        left=middle + 1
    else:
        right=middle - 1
print(best_length)