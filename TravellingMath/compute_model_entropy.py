"""Compute publication-match diversity from model_field_year_counts.csv.
Usage: python compute_model_entropy.py [input_csv] [output_directory]
No third-party dependencies. Unknown fields excluded from diversity.
"""
import csv, math, sys
from pathlib import Path
from collections import defaultdict
src=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('model_field_year_counts.csv')
out=Path(sys.argv[2]) if len(sys.argv)>2 else src.parent
out.mkdir(parents=True,exist_ok=True)
with src.open(newline='') as f: rows=list(csv.DictReader(f))
fields=sorted({r['field_id'] for r in rows if r['field_id']!='unknown'})
models=sorted({r['model_id'] for r in rows}); years=sorted({int(r['year']) for r in rows}); K=len(fields)
counts={}; baselines={}; names={}
for r in rows:
    m,y,f=r['model_id'],int(r['year']),r['field_id']; n=float(r['model_count']); b=int(r['field_total'])
    assert (m,y,f) not in counts and math.isfinite(n) and 0<=n<=b and n.is_integer()
    counts[m,y,f]=int(n); names[f]=r['field_name']
    assert baselines.get((y,f),b)==b
    baselines[y,f]=b
assert len(counts)==len(models)*len(years)*(K+1)
def entropy(p): return -sum(v*math.log(v) for v in p if v>0)
def jsd(p,q): return (entropy([(a+b)/2 for a,b in zip(p,q)])-(entropy(p)+entropy(q))/2)/math.log(2)
def metrics(m,ys,label,previous=None):
    c=[sum(counts[m,y,f] for y in ys) for f in fields]; b=[sum(baselines[y,f] for y in ys) for f in fields]
    n=sum(c); unk=sum(counts[m,y,'unknown'] for y in ys); total=sum(b)
    p=[v/n for v in c] if n else None; h=entropy(p) if p is not None else None
    # Equal-field weighting of within-field prevalence, a sensitivity indicator.
    rates=[v/w for v,w in zip(c,b)] if min(b)>0 else None
    adjusted=[v/sum(rates) for v in rates] if rates and sum(rates)>0 else None
    d_adj=math.exp(entropy(adjusted)) if adjusted is not None else None
    rec=dict(model_id=m,period=label,start_year=min(ys),end_year=max(ys),K=K,classified_matches=n,unclassified_matches=unk,unclassified_share=unk/(n+unk) if n+unk else None,classified_baseline=total,prevalence_per_10000=n/total*10000 if total else None,breadth=sum(v>0 for v in c),breadth_min_5=sum(v>=5 for v in c),shannon_entropy=h,normalized_entropy=h/math.log(K) if h is not None else None,effective_disciplines=math.exp(h) if h is not None else None,equal_field_weighted_effective_disciplines=d_adj,dominant_field=names[fields[c.index(max(c))]] if n else None,dominant_field_share=max(c)/n if n else None,js_divergence_previous_period=jsd(p,previous) if p is not None and previous is not None else None,low_count_lt_100=n<100)
    return rec,p
annual=[]; periods=[]
for m in models:
    prev=None
    for y in years:
        rec,prev=metrics(m,[y],str(y),prev); annual.append(rec)
    prev=None
    for s in range(min(years),max(years)+1,5):
        ys=[y for y in years if s<=y<s+5]; label=f'{ys[0]}–{ys[-1]}' + (' (partial)' if len(ys)<5 else '')
        rec,prev=metrics(m,ys,label,prev); periods.append(rec)
summary=[]
for m in models:
    a,b,c=[next(r for r in periods if r['model_id']==m and r['start_year']==s) for s in (2010,2015,2020)]
    row={'model_id':m}
    for r,s in [(a,'2010_2014'),(b,'2015_2019'),(c,'2020_2024')]:
        for key in ['classified_matches','shannon_entropy','normalized_entropy','effective_disciplines','breadth','breadth_min_5','prevalence_per_10000','equal_field_weighted_effective_disciplines','dominant_field','dominant_field_share','low_count_lt_100']:
            row[f'{key}_{s}']=r[key]
    row['change_effective_disciplines_2015_2019_to_2020_2024']=c['effective_disciplines']-b['effective_disciplines'] if c['effective_disciplines'] is not None and b['effective_disciplines'] is not None else None
    row['js_divergence_2015_2019_to_2020_2024']=c['js_divergence_previous_period']; summary.append(row)
def write(name,records):
    with (out/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0])); w.writeheader(); w.writerows([{k:round(v,8) if isinstance(v,float) else v for k,v in r.items()} for r in records])
write('model_entropy_annual.csv',annual); write('model_entropy_5year.csv',periods); write('model_entropy_summary.csv',summary)
print('K',K,'models',len(models),'annual',len(annual),'periods',len(periods),'baseline latest complete entropy',entropy([sum(baselines[y,f] for y in range(2020,2025))/sum(baselines[y,g] for y in range(2020,2025) for g in fields) for f in fields]))
for r in sorted(summary,key=lambda r:r['effective_disciplines_2020_2024'],reverse=True):
    def fmt(x): return f'{x:.2f}' if x is not None else 'NA'
    print(r['model_id'],r['classified_matches_2020_2024'],*[fmt(r[f'effective_disciplines_{s}']) for s in ['2010_2014','2015_2019','2020_2024']],fmt(r['shannon_entropy_2020_2024']),fmt(r['normalized_entropy_2020_2024']),fmt(r['change_effective_disciplines_2015_2019_to_2020_2024']),fmt(r['js_divergence_2015_2019_to_2020_2024']),fmt(r['equal_field_weighted_effective_disciplines_2020_2024']),sep=' | ')
