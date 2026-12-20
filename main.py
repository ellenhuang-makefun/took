import os,re
g=os.getenv;d=g('MAKEFUN_INPUT_DIR','/input');f=os.listdir(d)[0]
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write('%d'%sum(map(int,re.findall(
'took=(\\d+)ms',open(d+'/'+f).read()))))