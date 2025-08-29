N = int(input())
A = list(map(int,input(f"Enter {N} values ").split(" ")))
XOR = 0
for i in range(N):
  count = (i+1)*(N-i)
  if count % 2 == 1:
    XOR ^= A[i]
    
print(XOR)
    

