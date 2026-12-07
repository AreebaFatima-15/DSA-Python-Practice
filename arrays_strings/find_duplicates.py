numbers = [1, 2,2,2, 3, 2, 4, 5, 3]
new=[]
duplicate=[]
for i in numbers:
    if i in new:
        if i not in duplicate:
           duplicate.append(i)
    else:
        new.append(i)
print(duplicate)
#Time: O(n²) in the worst case.
#Space: O(n)
