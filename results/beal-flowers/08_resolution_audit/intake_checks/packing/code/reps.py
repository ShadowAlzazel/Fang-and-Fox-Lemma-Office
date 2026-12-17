# One representative (lexicographically smallest) per orbit of the 980 maximum 10-sets under
# Aut(C7 strong C7) = translations x coordinate reflections x swap (order 392). Writes reps.txt.
import itertools, sys
q=7; sets=[frozenset(map(int,l.split())) for l in open(sys.argv[1])]
G=[]
for s,e1,e2,t1,t2 in itertools.product([0,1],[1,-1],[1,-1],range(q),range(q)):
    def f(v,s=s,e1=e1,e2=e2,t1=t1,t2=t2):
        x,y=divmod(v,q)
        if s:x,y=y,x
        return ((e1*x+t1)%q)*q+(e2*y+t2)%q
    G.append(f)
rem=set(sets);reps=[]
while rem:
    S=min(rem,key=sorted); orb={frozenset(map(g,S)) for g in G}; rem-=orb; reps.append(sorted(S))
open('reps.txt','w').write('\n'.join(' '.join(map(str,r)) for r in reps)+'\n'); print(reps)
