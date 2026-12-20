import os,re
f,=os.listdir('/input')
open(f'/output/{f[:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open('/input/'+f).read())))))