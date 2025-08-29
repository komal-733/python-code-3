ntoys = int(input())
mlist = list(map(int,input().split()))
plist = mlist[:ntoys]
slist = mlist[ntoys:]
newlist=[]
for i in range(ntoys):
  newlist.extend([plist[i],slist[i]])
  
print(newlist)