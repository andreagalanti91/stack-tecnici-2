import re,json
P=open('/tmp/bc/site/img/cat.txt',errors='ignore').read().split('\f')
D=json.loads(re.search(r'window.CAVI=(\[.*\])',open('/tmp/bc/repo/baldassari-cavi/prodotti.js').read(),re.S).group(1))
pg=sorted(d['p'] for d in D)
ROW=re.compile(r'^\s*(\(?\d[^\n]*)$')
def tabelle(d):
    n=[x for x in pg if x>d['p']];e=n[0] if n else d['p']+3;out=[]
    for i in range(d['p']-1,min(e-1,len(P))):
        ls=P[i].split('\n');h0=None;h=[];rows=[]
        for l in ls:
            if h0 is None:
                if re.search(r'Formazione|Sezione',l) and re.search('Ø|Resistenza',l): h0=1;h=[l];rows=[]
                continue
            t=re.split(r'\s{2,}',l.strip()) if l.strip() else []
            if re.search(r'Formazione',l) and rows: out.append((i+1,h,rows));h=[l];rows=[];continue
            if len(t)>=4 and re.match(r'^[\d(]',t[0]) and sum(bool(re.match(r'^[\d,.\-–/ xGX()+]+$',x)) for x in t)>=len(t)-2: rows.append(t)
            elif not rows: 
                if l.strip(): h.append(l)
            elif re.match(r'\s*N\.?B',l): break
        if rows: out.append((i+1,h,rows))
    return out
if __name__=='__main__':
    from collections import defaultdict,Counter
    G=defaultdict(list)
    for d in D:
        T=tabelle(d)
        if not T: print('NO',d['n'],d['p'])
        for pag,h,r in T:
            c=Counter(len(x) for x in r)
            sig=re.sub(r'\s+',' ',' '.join(h[:7]));G[(sig,max(c,key=c.get))].append((d['n'],pag,dict(c),h,r))
    print(len(G))
    for (s,n),v in G.items():
        print('\n@@',n,'col;',[(x[0],x[1],x[2]) for x in v]);print('\n'.join(l[6:200].rstrip() for l in v[0][3][:7]));print('   >',v[0][4][0])
