import os,re
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input');o=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
open(f'{o}/{f[:-2]}out','w').write(str(sum(map(int,re.findall(r'took=(\d{1,30})ms',open(i+'/'+f).read())))))
