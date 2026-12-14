import os
e, = os.scandir('/input')
f = open(e.path.replace('in','out'),'w')
for s in open(e.path).read().split(' ')[1:]:
 n = int(s.split()[0])+1;s+=' '*n
 d = {s.find('E'):0};a = [*d]
 for i in a:
  for j in i+n,i-n,i+1,i-1:
   if s[j]in'.S'and j not in d:d[j]=d[i]+1;a+=j,
 print(d.get(s.find('S'),-1),file=f)