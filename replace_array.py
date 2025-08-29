size = int(input("Size of Array "))
a = list(map(int,input("Values of array ").split()))
max_right = -1
for i in range(size-1,-1,-1):
    curr = a[i]
    a[i]  = max_right
    if curr > max_right:
      max_right = curr
  
print(a)