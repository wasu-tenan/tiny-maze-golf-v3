import glob,re
f,=glob.glob('/input/*')
o=open('/output/'+f[7:-2]+'out','w')
for c,b in re.findall(r' (\d+)(\D+)',open(f).read()):
 c=int(c);g=b+'#'*c;s,e=map(g.index,'SE');v=s={s};d=0
 while s and e not in s:v|=s;s={i+k for k in(1,-1,~c,-~c)for i in s if g[i+k]>'#'}-v;d+=1
 print(d if s else-1,file=o)
