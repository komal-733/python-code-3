n = int(input("size of the first sequence "))
s1=input("first sequence ")
m=int(input("size of the second sequence "))
s2=input("second sequence ")
word = ""
l=min(m,n)
for i in range(l):
  word += s1[i]+s2[i]

left_string=""
if n > l:
  left_string = s1[l:]
else:
  left_strong = s2[l:] 

word += left_string

print (word)