"""Dal testo del catalogo (pdftotext -layout) alle schede dei 79 cavi."""
import re,sys,json,unicodedata
from collections import Counter
sys.path.insert(0,'/tmp/bc/w')
from tab import D,tabelle
from sch import ita,testa
CAMPI=['Conduttore','Conduttori','Isolante','Riempitivo','Schermo','Nastro','Armatura','Barriera','Guaina esterna','Guaina interna','Guaina','Guainetta','Colore anime','Colore guaina','Colore isolante','Colori','Colore','Marcatura a inchiostro','Marcatura a incisione','Marcatura','Separatore','Rivestimento','Protezione','Cordatura','Assemblaggio','Anima','Isolante e guaina','Resistenza al fuoco']
def unisci(L):
    s=''
    for l in L:
        if not l: continue
        s=s[:-1]+l if s.endswith('-') and l[:1].islower() else (s+' '+l if s else l)
    return s.strip()
def colonne(h,n):
    H=re.sub(r'\s+',' ',' '.join(h[:7])); r1=h[0]; c=[]
    if n==5: return ['Sezione mm²','Formazione mm','Ø esterno mm','Resistenza a 20 °C ohm/km','Tipologia']
    if 'monofase' in H: return ['Formazione mm²','Ø conduttore mm','Isolante mm','Ø esterno mm','Peso kg/km','Resistenza ohm/km','Portata monofase A','Portata trifase A']
    if 'Matricola' in r1: c.append('Matricola ENEL')
    c.append('Formazione mm²')
    if 'Classe' in r1: c.append('Classe conduttore')
    c.append('Ø conduttore mm')
    k=r1.count('Spessore')
    if 'minimo isolante' in H: c+= (['Isolante neutro mm'] if k==3 else [])+['Isolante + guaina, minimo mm','Isolante + guaina, medio mm']
    elif k==1: c.append('Isolante mm')
    else: c+=['Isolante mm','Guaina, minimo mm' if re.search('medio minimo',re.sub(r'\s+',' ',h[1])) else 'Guaina mm']
    c+=['Ø esterno max mm' if 'massimo' in h[1] else 'Ø esterno mm','Peso kg/km','Resistenza a 20 °C ohm/km']
    r=n-len(c); T='40' if '40°C' in H else '30'
    if r==0: return c
    if r==1: c.append('Portata in aria libera, 30 °C A' if re.search('aria libera|free in air',H) else 'Portata in tubo in aria, 30 °C A')
    elif r==4: c+=['Portata in aria libera, 30 °C A','Portata in tubo in aria, 30 °C A','Portata interrato, 20 °C A','Portata in tubo interrato, 20 °C A']
    elif r==2:
        if 'Singolo cavo' in H: c+=['Portata, un cavo in aria, 60 °C A','Portata, due cavi adiacenti, 60 °C A']
        elif 'a 50°C' in H: c+=['Portata in tubo in aria, 30 °C A','Portata in tubo in aria, 50 °C A']
        elif 'tubo interrato' in H: c+=['Portata in tubo in aria, 30 °C A','Portata in tubo interrato, 20 °C A']
        elif 'Interrato' in H: c+=['Portata in aria libera, 30 °C A','Portata interrato, 20 °C A']
        else:
            a,b=('aria libera','tubo in aria') if H.index('n aria libera')<H.index('n tubo in aria') else ('tubo in aria','aria libera')
            c+=[f'Portata in {a}, {T} °C A',f'Portata in {b}, {T} °C A']
    return c
def riga(r,n):
    if len(r)==n: return r
    m=re.match(r'^(\S+) +(\d\S*/\S+)$',r[0]) or None
    if m: r=[m.group(1),m.group(2)]+r[1:]
    elif len(r)>1 and (m:=re.match(r'^(\S+N?) +(\d\S*/\S+)$',r[1])): r=[r[0],m.group(1),m.group(2)]+r[2:]
    return r+['']*(n-len(r))
out=[];viste=Counter(re.sub(r'\W+','-',d['n']).strip('-').lower() for d in D);prob=[]
for d in D:
    o=ita(d);i1=o.index('CARATTERISTICHE TECNICHE');i2=o.index('Condizioni di impiego')
    corpo=o[1:i1];sez=[['descr',[]]]
    for l in corpo:
        if l in CAMPI: sez.append([l,[]])
        else: sez[-1][1].append(l)
    car=[];buf=None
    for l in o[i1+1:i2]:
        if not l: continue
        if ':' in l and not l.startswith('('): car.append(l)
        elif car: car[-1]+=' '+l
    uso=[]
    for l in o[i2+1:]:
        if re.fullmatch(r'\d{1,3}|®',l): break
        uso.append(l)
    t=testa(d);norme=[]
    for l in t.split('\n'):
        m=re.match(r'^\s{4,12}(\S.*?)\s{2,}([A-Z][^/]*?)/[A-Z]\S+.*',l)
        if m and not re.search('CPR',m.group(1)): norme.append([re.sub(r'\s+',' ',m.group(1)),m.group(2).strip()])
    dop=re.findall(r'DoP n°\s*([\d/]+(?:\s*\([^)]*\))?)',t)
    T=[]
    for pag,h,r in tabelle(d):
        n=Counter(map(len,r)).most_common(1)[0][0];c=colonne(h,n)
        if len(c)!=n: prob.append((d['n'],pag,n,c))
        R=[riga(x,n) for x in r]
        if T and T[-1]['c']==c: T[-1]['r']+=R
        else: T.append({'c':c,'r':R})
    s=re.sub(r'\W+','-',d['n']).strip('-').lower()
    if viste[s]>1: s+=f"-{d['p']}"
    k={'s':s,**d,'d':unisci(sez[0][1]),'k':[[a,unisci(b)] for a,b in sez[1:]],'x':[re.sub(r' +',' ',x) for x in car],'i':unisci(uso),'norme':norme,'dop':dop,'tab':T}
    out.append(k)
    if not k['d'] or not k['i'] or not T or not norme: prob.append((d['n'],d['p'],'vuoto'))
json.dump(out,open('/tmp/bc/w/cavi.json','w'),ensure_ascii=False,indent=0)
print(prob);print(len({x['s'] for x in out}))
if __name__=='__main__':
    for i in (1,9,24,27,43,60): x=dict(out[i]);x['tab']=[(t['c'],t['r'][0],len(t['r'])) for t in x['tab']];print(json.dumps(x,ensure_ascii=False)[:2300],'\n')
    print([ (x['n'],a) for x in out for a,b in x['k'] if not b]); print([(x['n'],x['d'][-60:]) for x in out if len(x['d'])>330])
