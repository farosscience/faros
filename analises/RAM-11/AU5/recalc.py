import csv, json, statistics as st, sys
from scipy.stats import fisher_exact, ks_2samp
rows=list(csv.DictReader(open(sys.argv[1])))
res=json.load(open(sys.argv[2]))
mine={c['i']:c['checkpoints'] for c in res['cadeias']}
print("== comparação")
for i,cp in sorted(mine.items()):
    r=rows[i]
    for k,s in (('5xm','5m'),('10xm','10m')):
        c=cp[k]
        print(i,k,
          c['Omega'],r['omega_'+s], c['R_b'],r['R_b_'+s], repr(c['R_b'])==r['R_b_'+s] or float(r['R_b_'+s])==c['R_b'],
          c['fecho'],r['fecho_'+s], c['aceitas'],r['aceitas_'+s])
def pct(v,p):
    v=sorted(v); h=(len(v)-1)*p; lo=int(h); f=h-lo
    return v[lo]+(v[min(lo+1,len(v)-1)]-v[lo])*f
assert [int(r['i']) for r in rows]==list(range(100))
for s in ('5m','10m'):
    O=[int(r['omega_'+s]) for r in rows]; R=[float(r['R_b_'+s]) for r in rows]; F=[int(r['fecho_'+s]) for r in rows]
    print("==",s)
    for nome,v,real in (('Omega',O,7),('R_b',R,3.5550829449345085),('fecho',F,3420)):
        lo,hi=pct(v,.0125),pct(v,.9875)
        print(nome,"IC",lo,hi,"dentro",lo<=real<=hi,"abaixo/igual/acima",sum(x<real for x in v),sum(x==real for x in v),sum(x>real for x in v),"mediana",st.median(v),"min/max",min(v),max(v))
    from collections import Counter; print("Omega dist",Counter(O))
    print("aceitação média",sum(int(r['aceitas_'+s]) for r in rows)/100/((5 if s=='5m' else 10)*23949))
    R7=[x for x,o in zip(R,O) if o==7]; R6=[x for x,o in zip(R,O) if o==6]
    print("med R_b|Ω=6",st.median(R6),"|Ω=7",st.median(R7),"n7",len(R7),"R7 abaixo real",sum(x<3.5550829449345085 for x in R7))
    a=sum(o==7 for o in O[:50]); b=sum(o==7 for o in O[50:])
    print("Ω=7 grupos",a,b,"Fisher",fisher_exact([[a,50-a],[b,50-b]]).pvalue)
    print("KS A/B R_b",ks_2samp(R[:50],R[50:]).pvalue,"fecho",ks_2samp(F[:50],F[50:]).pvalue)
O5=[int(r['omega_5m']) for r in rows];O10=[int(r['omega_10m']) for r in rows]
R5=[float(r['R_b_5m']) for r in rows];R10=[float(r['R_b_10m']) for r in rows]
F5=[int(r['fecho_5m']) for r in rows];F10=[int(r['fecho_10m']) for r in rows]
print("KS 5m vs 10m (mesmas cadeias, NÃO independentes): R_b",ks_2samp(R5,R10).pvalue,"fecho",ks_2samp(F5,F10).pvalue)
import numpy as np
print("corr 5m-10m R_b",np.corrcoef(R5,R10)[0,1],"fecho",np.corrcoef(F5,F10)[0,1],"Omega",np.corrcoef(O5,O10)[0,1])
