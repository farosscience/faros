#!/usr/bin/env python3
"""RAM-06 T2: independent computation from the edge TSV; standard library."""
import argparse, collections, concurrent.futures, csv, hashlib, heapq, json, math, pathlib, random, statistics, sys
ROOT = 'Mathlib.NumberTheory.LSeries.ZetaZeros'
EXPECTED = '2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713'

def load(path):
    raw = pathlib.Path(path).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == EXPECTED, digest
    strings = [tuple(line.split('\t')) for line in raw.decode('utf-8').splitlines() if line]
    assert all(len(x) == 2 and x[0] != x[1] for x in strings)
    assert len(strings) == len(set(strings))
    names = sorted({v for e in strings for v in e})
    ix = {v:i for i,v in enumerate(names)}
    edges = tuple(sorted((ix[a], ix[b]) for a,b in strings))
    return digest,names,edges,ix[ROOT]

def adjacency(edges,n):
    adj = [[] for _ in range(n)]
    for a,b in edges: adj[a].append(b)
    for ch in adj: ch.sort()
    return adj

def degrees(edges,n):
    out = [0]*n; inc = [0]*n
    for a,b in edges: out[a] += 1; inc[b] += 1
    return out,inc

def topological(edges,n):
    rev = [[] for _ in range(n)]; pending = [0]*n
    for a,b in edges: rev[b].append(a); pending[a]+=1
    q = [v for v in range(n) if not pending[v]]; heapq.heapify(q); order = []
    while q:
        v = heapq.heappop(q); order.append(v)
        for a in rev[v]:
            pending[a]-=1
            if not pending[a]: heapq.heappush(q,a)
    assert len(order)==n, 'Graph contains a cycle'
    rank = [0]*n
    for i,v in enumerate(order): rank[v]=i
    assert all(rank[b] < rank[a] for a,b in edges)
    return rank

def metrics(edges,n,root,mode='BFS'):
    adj = adjacency(edges,n); parent = {root:None}; discovery=[root]
    children = collections.defaultdict(list)
    if mode == 'BFS':
        frontier=[root]
        while frontier:
            nxt=[]
            for a in sorted(frontier):
                for b in adj[a]:
                    if b not in parent:
                        parent[b]=a; children[a].append(b); nxt.append(b)
            discovery.extend(nxt); frontier=nxt
    elif mode == 'DFS':
        stack=[(root,iter(adj[root]))]
        while stack:
            a,it=stack[-1]
            try: b=next(it)
            except StopIteration:
                stack.pop(); continue
            if b not in parent:
                parent[b]=a; children[a].append(b); discovery.append(b)
                stack.append((b,iter(adj[b])))
    else: raise ValueError(mode)
    orders={}
    for a in reversed(discovery):
        ch=children[a]
        if not ch: orders[a]=1
        else:
            m=max(orders[b] for b in ch)
            orders[a]=m+(sum(orders[b]==m for b in ch)>=2)
    omega=orders[root]
    counts=collections.Counter(orders[v] for v,p in parent.items() if p is None or orders[p]>orders[v])
    nk=[counts[k] for k in range(1,omega+1)]
    assert all(nk)
    if omega==1: rb=None
    else:
        x=list(range(1,omega+1)); y=[math.log(v) for v in nk]
        xm=statistics.mean(x); ym=statistics.mean(y)
        slope=sum((a-xm)*(b-ym) for a,b in zip(x,y))/sum((a-xm)**2 for a in x)
        rb=math.exp(-slope)
    return dict(omega=omega,N_k=nk,R_b=rb,closure=len(parent))

def init(edges,n,root,rank):
    global E,N,R,T,D,S
    E=edges; N=n; R=root; T=rank; D=degrees(edges,n); S=set(edges)

def one(i):
    seed=20261128+i; rng=random.Random(seed)
    e=list(E); s=set(e); rank=T; m=len(e); indices=range(m)
    attempts=10*m; accepted=0; sample=rng.sample
    for _ in range(attempts):
        j,k=sample(indices,2)
        a,b=e[j]; c,d=e[k]
        if a==c or b==d: continue
        if rank[d]>=rank[a] or rank[b]>=rank[c]: continue
        ad=(a,d); cb=(c,b)
        if ad in s or cb in s: continue
        s.remove(e[j]); s.remove(e[k]); s.add(ad); s.add(cb)
        e[j]=ad; e[k]=cb; accepted+=1
    assert len(e)==len(s)==m and set(e)==s
    assert degrees(e,N)==D
    assert all(rank[b]<rank[a] for a,b in e)
    result=metrics(e,N,R)
    return dict(i=i,seed=seed,**result,attempts=attempts,accepted=accepted,acceptance=accepted/attempts,original_edges_retained=len(s&S),retention=len(s&S)/m)

def pct(values,p):
    x=sorted(values); h=(len(x)-1)*p; lo=math.floor(h); hi=math.ceil(h)
    return x[lo]+(x[hi]-x[lo])*(h-lo)

def main():
    parser=argparse.ArgumentParser(); parser.add_argument('graph'); parser.add_argument('--out',default='.'); parser.add_argument('--workers',type=int,default=4)
    a=parser.parse_args(); out=pathlib.Path(a.out); out.mkdir(parents=True,exist_ok=True)
    digest,names,edges,root=load(a.graph); n=len(names); rank=topological(edges,n)
    bfs=metrics(edges,n,root); dfs=metrics(edges,n,root,'DFS')
    print('REAL',digest,n,len(edges),bfs,dfs,flush=True)
    with concurrent.futures.ProcessPoolExecutor(max_workers=a.workers,initializer=init,initargs=(edges,n,root,rank)) as pool:
        rows=[]
        for row in pool.map(one,range(100)):
            rows.append(row)
            if len(rows)%10==0: print('NULOS',len(rows),flush=True)
    fields=['i','seed','omega','N_k','R_b','closure','attempts','accepted','acceptance','original_edges_retained','retention']
    with (out/'RAM06_T2_nulos_auditoria.tsv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n'); w.writeheader()
        for r in rows: w.writerow({**r,'N_k':','.join(map(str,r['N_k']))})
    summary=dict(sha256=digest,python=sys.version,vertices=n,edges=len(edges),root=ROOT,BFS=bfs,DFS=dfs,null_count=len(rows),attempts_total=sum(r['attempts'] for r in rows),accepted_total=sum(r['accepted'] for r in rows),mean_acceptance=statistics.mean(r['acceptance'] for r in rows),mean_retention=statistics.mean(r['retention'] for r in rows),closure_min=min(r['closure'] for r in rows),closure_median=statistics.median(r['closure'] for r in rows),closure_max=max(r['closure'] for r in rows))
    for stat in ('omega','R_b'):
        vals=[r[stat] for r in rows]; real=bfs[stat]; lo=pct(vals,.0125); hi=pct(vals,.9875)
        summary[stat+'_null']=dict(interval=[lo,hi],below=sum(v<real for v in vals),equal=sum(v==real for v in vals),above=sum(v>real for v in vals),outside=not lo<=real<=hi)
    summary['decision']='sim, difere' if any(summary[k+'_null']['outside'] for k in ('omega','R_b')) else 'não'
    (out/'RAM06_T2_resumo_execucao.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False,indent=2),flush=True)

if __name__=='__main__': main()
