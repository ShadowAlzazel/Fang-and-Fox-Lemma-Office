import os,re,sys,collections
ROOT='lean'
def path(mod): return os.path.join(ROOT,*mod.split('.'))+'.lean'
def imports(mod):
    p=path(mod)
    if not os.path.exists(p): return []
    out=[]
    for line in open(p,encoding='utf8'):
        m=re.match(r'\s*(?:public\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)',line)
        if m and m.group(1).startswith('OAI'): out.append(m.group(1))
    return out
def closure(start):
    seen=set();st=[start]
    while st:
        m=st.pop()
        if m in seen: continue
        seen.add(m); st+=imports(m)
    return seen
if __name__=='__main__':
    mode=sys.argv[1]; mod=sys.argv[2]
    if mode=='imp': print('\n'.join(imports(mod)))
    elif mode=='clo':
        c=closure(mod)
        lines=lambda m: sum(1 for _ in open(path(m),encoding='utf8')) if os.path.exists(path(m)) else 0
        cnt=collections.Counter(); ln=collections.Counter()
        for m in c:
            parts=m.split('.')
            key='.'.join(parts[:5]) if parts[2]=='Beal' else '.'.join(parts[:4])
            cnt[key]+=1; ln[key]+=lines(m)
        for k,v in sorted(ln.items(),key=lambda x:-x[1]): print(v,cnt[k],k)
        print('total',sum(ln.values()),len(c))
