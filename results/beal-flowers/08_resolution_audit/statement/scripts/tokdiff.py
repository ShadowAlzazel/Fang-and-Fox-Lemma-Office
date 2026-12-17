import sys, re, difflib
def defblock(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    for i,l in enumerate(lines):
        if l.startswith('def bealConjecture'):
            blk = []
            j = i
            while j < len(lines) and lines[j].strip():
                blk.append(lines[j]); j += 1
            return i+1, j, '\n'.join(blk)
    raise SystemExit('no def in '+path)
def toks(s):
    return re.findall(r'[A-Za-z_][A-Za-z0-9_.]*|\d+|\S', s)
ref = sys.argv[1]
s0, e0, b0 = defblock(ref); t0 = toks(b0)
print(f'REF {ref} lines {s0}-{e0}: {len(t0)} tokens')
for p in sys.argv[2:]:
    s, e, b = defblock(p); t = toks(b)
    print(f'{p} lines {s}-{e}: {len(t)} tokens; identical tokens: {t==t0}; identical bytes: {b==b0}')
    for op in difflib.SequenceMatcher(None, t0, t).get_opcodes():
        if op[0] != 'equal': print('  DIFF', op, t0[op[1]:op[2]], t[op[3]:op[4]])
# theorem line
for p in sys.argv[1:]:
    for i,l in enumerate(open(p,encoding='utf-8')):
        if 'theorem beal_conjecture ' in l: print(p, i+1, repr(l.rstrip()))
for p in sys.argv[1:]:
    data = open(p,'rb').read()
    print(p, 'non-ascii chars:', sorted(set(c for c in data.decode('utf-8') if ord(c)>127)))
