import re,sys
sys.path.insert(0,'/tmp/bc/w')
from tab import P,D
def ita(d):
    t=P[d['p']-1];ls=t.split('\n');a=[i for i,l in enumerate(ls) if 'DESCRIZIONE' in l and 'DESCRIPTION' in l]
    if not a: return None
    x=ls[a[0]].index('DESCRIPTION');out=[]
    for l in ls[a[0]:]:
        if not l.strip(): out.append('');continue
        m=None
        for k in re.finditer(r'(?<=\s\s)\S',l):
            if k.start()>=x-9: m=k.start();break
        s=(l[:m] if m else l).strip()
        if not m and len(l)-len(l.lstrip())>=x-9: s=''
        out.append(re.sub(r'\s+',' ',s))
    return out
def testa(d):
    t=P[d['p']-1];return t[:t.find('DESCRIZIONE')]
if __name__=='__main__':
    from collections import Counter
    c=Counter()
    for d in D:
        o=ita(d)
        if not o: print('NO',d['n'],d['p']);continue
        c.update(set(x for x in o if len(x)<48))
    for k,v in c.most_common(130): print(v,'|',k)
    print(testa(D[1]));print('\n'.join(ita(D[45])))
