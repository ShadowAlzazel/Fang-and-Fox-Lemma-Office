import os,re,sys,json
root='lean'
start=sys.argv[1:]
seen={};ext=set();stack=list(start)
while stack:
    m=stack.pop()
    if m in seen: continue
    p=os.path.join(root,*m.split('.'))+'.lean'
    if not os.path.exists(p):
        ext.add(m); seen[m]=None; continue
    seen[m]=p
    for line in open(p,encoding='utf-8'):
        mm=re.match(r'\s*(?:public\s+)?(?:meta\s+)?import\s+(\S+)',line)
        if mm: stack.append(mm.group(1))
files=sorted(v for v in seen.values() if v)
json.dump({'files':files,'external':sorted(ext)},open('08_resolution_audit/leanmap/closure.json','w'),indent=0)
print(len(files),'local files')
from collections import Counter
c=Counter('.'.join(os.path.relpath(f,root).split('/')[:3]) for f in files)
for k,v in sorted(c.items()): print(v,k)
ce=Counter(e.split('.')[0] for e in ext)
print(ce)
lines=sum(sum(1 for _ in open(f)) for f in files); print('lines',lines)
