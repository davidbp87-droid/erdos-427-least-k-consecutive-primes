
import csv,json
rows=list(csv.DictReader(open('table.csv')))
for r in rows:
 for k in r:r[k]=int(r[k])
N=200000
res=dict(N=N,D=rows[-1]['d'],unresolved_total=sum(r['unresolved'] for r in rows),
 overall_max=max(rows,key=lambda r:r['max_k']),
 mean_k_over_d_at=[ [d,rows[d-1]['sum_k']/(N+1)] for d in [10,100,500,1000]],
 max_k_at=[[d,rows[d-1]['max_k'],rows[d-1]['argmax_n']] for d in [10,100,500,1000]])
json.dump(res,open('results.json','w'),indent=1);print(res)
