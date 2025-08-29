
N = int(input("Enter no. of sun "))
M= int(input("Enter no. of panets per sun "))

max_moon = 0
for i in range(N):
  total_moon = 0
  for j in range(M):
    moon = int(input(f"Enter no. of moon for planet {j+1} in {i+1} sun "))
    total_moon += moon
  max_moon = max (total_moon,max_moon)
  
print(max_moon)
