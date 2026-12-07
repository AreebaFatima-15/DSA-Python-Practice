arr=[10, 20, 5, 40, 30]
max=arr[0]
sec_max=None
for i in arr:
    if i>max:
        sec_max=max
        max=i
    elif i!=max:
        if sec_max is None or i>sec_max:
            sec_max=i

print("Second largest:", sec_max)
#Time complexity: O(n)
#Space complexity: O(1)
