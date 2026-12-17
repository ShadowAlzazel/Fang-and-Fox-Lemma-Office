import json,re,os,sys
root='lean/'
files=json.load(open('08_resolution_audit/leanmap/closure.json'))['files']
def strip_comments(s):
    # remove nested block comments and line comments, keep newlines; strings kept
    out=[];i=0;depth=0;n=len(s)
    while i<n:
        if s.startswith('/-',i):
            depth+=1;i+=2;continue
        if depth and s.startswith('-/',i):
            depth-=1;i+=2;continue
        if depth:
            out.append('\n' if s[i]=='\n' else ' ');i+=1;continue
        if s.startswith('--',i):
            j=s.find('\n',i); j=n if j<0 else j
            out.append(' '*(j-i)); i=j; continue
        if s[i]=='"':
            j=i+1
            while j<n and s[j]!='"':
                j+= 2 if s[j]=='\\' else 1
            out.append(s[i:j+1]); i=j+1; continue
        out.append(s[i]);i+=1
    return ''.join(out)
pats={
 'sorry':r'\bsorry\b','admit':r'\badmit\b','axiom':r'^\s*(?:@\[[^\]]*\]\s*)?(?:private\s+|protected\s+|noncomputable\s+)*axiom\b',
 'native_decide':r'native_decide','ofReduceBool':r'ofReduceBool|reduceBool|Lean\.reduceNat|ofReduceNat',
 'decide':r'\bdecide\b','decide_true':r'decide\s*:=\s*true','kernel_decide':r'decide\s*\+kernel|\+kernel',
 'implemented_by':r'implemented_by','extern':r'@\[\s*extern','unsafe':r'\bunsafe\b','opaque':r'\bopaque\b',
 '#eval':r'#eval','run_cmd':r'\brun_cmd\b|\brun_tac\b|\brun_elab\b|\brun_meta\b','initialize':r'\binitialize\b|builtin_initialize',
 'IO':r'\bIO\b','maxHeartbeats0':r'maxHeartbeats\s+0','maxHeartbeats':r'maxHeartbeats','maxRecDepth':r'maxRecDepth',
 'skipKernelTC':r'skipKernelTC|debug\.skip','macro':r'^\s*(?:@\[[^\]]*\]\s*)?(?:scoped\s+|local\s+)?(?:syntax|macro|macro_rules|elab|elab_rules|notation|infix\w*|prefix|postfix)\b',
 'set_option':r'set_option','meta':r'\bmeta\b','instance_prio':r'attribute\s*\[\s*-?instance','Decidable':r'\bDecidable\b',
 'csimp':r'@\[\s*csimp','irreducible_def':r'irreducible_def','ofNat_kernel':r'Nat\.ble|Nat\.beq',
 'local_instance_override':r'attribute\s*\[\s*local',
 'export_or_open_private':r'open private|import all',
 'reduceBool_option':r'kernel\.|Elab\.async|compiler\.',
 'Lean.Expr':r'\bLean\.\w|\bMetaM\b|\bTacticM\b|\bCommandElabM\b|\bTermElabM\b',
 'addDecl':r'addDecl|mkAuxTheorem|addAndCompile|Environment',
}
res={k:[] for k in pats}
for f in files:
    s=open(f,encoding='utf-8').read(); t=strip_comments(s)
    for ln,(line) in enumerate(t.split('\n'),1):
        for k,p in pats.items():
            if re.search(p,line): res[k].append((os.path.relpath(f,root),ln,s.split('\n')[ln-1].strip()[:160]))
json.dump(res,open('08_resolution_audit/leanmap/scan.json','w'),indent=0)
for k,v in res.items(): print(f'{k:24s}{len(v):6d}  files={len(set(a for a,_,_ in v))}')
