from pathlib import Path
import pandas as pd, numpy as np, re
dest=Path(__file__).resolve().parent
t=dest
x=pd.read_csv(t/'original_Dirichlet_field_counts.csv',dtype={'field_id':str});x=x.rename(columns={x.columns[0]:'model_id',x.columns[1]:'query_id','field':'field_name'});x.to_csv(dest/'Dirichlet_field_counts_clean.csv',index=False)
for f in t.glob('Dimensions*'):
 a=pd.read_csv(f); label='dirichlet' if 'Dirichlet' in f.name else 'microbiome'; records=[]
 for _,r in a.iterrows():
  cats=str(r['Fields of Research (ANZSRC 2020)']).split(';')
  for c in set(c.strip() for c in cats):
   m=re.match(r'^(\d{2}|\d{4})\s+(.+)$',c)
   if m: records.append((r['Publication ID'],int(r.PubYear),m[1],m[2]))
 z=pd.DataFrame(records,columns=['publication_id','year','field_id','field_name']).drop_duplicates();z.to_csv(dest/f'{label}_publication_fields.csv',index=False)
 g=z.groupby(['year','field_id','field_name']).size().rename('publication_count').reset_index();g.to_csv(dest/f'{label}_field_year_counts.csv',index=False)
 annual=a.groupby('PubYear').agg(publications=('Publication ID','nunique'),citations=('Times cited','sum')).reset_index();annual['citations_mean']=annual.citations/annual.publications
 for level in [2,4]:
  q=g[g.field_id.str.len()==level].copy();q['period_start']=1980+5*((q.year-1980)//5)
  for time in ['year','period_start']:
   v=q.groupby([time,'field_id']).publication_count.sum().reset_index(); out=[]; prev=None; prevtime=None
   for y,h in v.groupby(time):
    counts=h.set_index('field_id').publication_count; probs=counts/counts.sum(); H=-(probs*np.log(probs)).sum(); js=np.nan
    if prev is not None and y-prevtime==(1 if time=='year' else 5):
     pp,qq=probs.align(prev,fill_value=0); mid=(pp+qq)/2; ent=lambda s: -(s[s>0]*np.log(s[s>0])).sum();js=(ent(mid)-(ent(pp)+ent(qq))/2)/np.log(2)
    out.append({time:y,'field_assignments':counts.sum(),'breadth':len(counts),'breadth_min_5':(counts>=5).sum(),'shannon_entropy':H,'effective_disciplines':np.exp(H),'dominant_field_id':counts.idxmax(),'dominant_field_share':probs.max(),'js_divergence_previous_period':js,'low_count_lt_100':counts.sum()<100});prev=probs;prevtime=y
   pd.DataFrame(out).to_csv(dest/f'{label}_{level}digit_{time}_diversity.csv',index=False)
 annual.to_csv(dest/f'{label}_annual_publications.csv',index=False)
