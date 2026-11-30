import os,json,math
M=lambda x:sorted(x)[len(x)>>1]
def Z(t,v):
 a,b=zip(*filter(lambda p:p[1]>-.8,zip(t,map(math.log10,v))))
 m=len(a)
 if m<15 or a[-1]<14+a[0]:return"insufficient_data",None
 j=M(b);p=b.index(max(b))
 if b[p]>j+.25:
  s=e=p
  while s and b[s-1]>j+.1:s-=1
  while e<m-1 and b[e+1]>j+.1:e+=1
  if e>s+2 and b[-1]<j+.1:return"spike_recovery",a[s]
 k=max(range(6,m-6),key=lambda j:abs(sum(b[:j])*m-sum(b)*j))
 if b[-1]-M(b[:k])>.06:
  jj=k-1
  while jj and b[jj]-M(b[:k])>.04:jj-=1
  return("sustained_rise"if b[-1]-M(b[k:8+k])>.08 else"step_stable"),a[jj]
 return"no_change",None
G=os.getenv;i=G("MAKEFUN_INPUT_DIR","/input");o=G("MAKEFUN_OUTPUT_DIR","/output")
for f in os.listdir(i):
 t,v=json.load(open(i+"/"+f)).values()
 a,b=Z(t,v)
 json.dump({"label":a,"onset_time":b},open(o+"/"+f[:-2]+"out","w"))
