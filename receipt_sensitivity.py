"""Sensitivity analysis of negative model ages at manuscript receipt.
Run: python receipt_sensitivity_Nov29.py [papers.csv]
Requires pandas >=2, numpy, scipy, statsmodels.
No changes are made to the input CSV.
"""
import sys
from pathlib import Path
import pandas as pd, numpy as np, statsmodels.formula.api as sm, scipy.stats as st
P=Path(__file__).resolve().parent
INPUT=Path(sys.argv[1]) if len(sys.argv)>1 else P/'papers.csv'
x0=pd.read_csv(INPUT, low_memory=False)

def prepare():
    x=x0.copy()
    for c,k in [('Model release','r'),('Online date','o'),('Received date','t'),('Successor release','s')]: x[k]=pd.to_datetime(x[c],format='mixed',errors='coerce')
    x['age']=(x.o-x.r).dt.days;x['year']=x.o.dt.year;x['fmt']=x['Publication type'];x['src']=x['Origin-general source'];x['model']=x['Selected model'].str.strip();x['ass']=x.Assessor.fillna('Undetermined');x['comp']=x['Evaluation complexity'].fillna('Undetermined');x['disc']=x['Refined analysis field'].fillna('Unclear / missing');x['setting']=x['Evaluation setting'].fillna('Unclear / missing').replace('Not applicable','Unclear / missing')
    a=x[(x['Analysis eligible']==1)&(x['Study cohort']=='Comparative LLM study')].copy(); n0=len(a)
    # Reconstructed screening, excluding non-general-purpose or insufficiently specific labels.
    exclude=['BioGPT','BioMistral','ChatBode-7B / DrBode models','Copilot','DALLÂ·E 3','MedGemma 1.5 4B','Meditron','T5','Perplexity, Llama 2 Chat (7B, 13B, 70B) and ChatGPT']
    a=a[~a.model.isin(exclude)&a.year.between(2023,2026)&a.age.notna()];n1=len(a);a=a[a.fmt.isin(['Journal article','Preprint','Conference proceeding','Book chapter'])];n2=len(a);a['doi_norm']=a.DOI.str.lower().str.strip().str.replace(r'^https?://(dx\.)?doi\.org/','',regex=True);a=a.sort_values('r',ascending=False).drop_duplicates(['doi_norm','o']).copy();assert a.age.min()>=0
    for c in ['disc','setting']:
     counts=a[c].value_counts();a[c]=a[c].where(a[c].map(counts)>=25,'Other (pooled)')
    a['succ']=(a.s>a.r)&a['Successor relationship'].str.contains('Same-provider succession candidate|API-lineage replacement|Same-family update candidate|Same-line version candidate',case=False,na=False);a['after']=a.o>a.s

    j=a[a.fmt=='Journal article'].copy()
    p=a[a.fmt=='Preprint'].copy()
    j['v']=pd.to_datetime(j['Last reported revised date'],format='mixed',errors='coerce')
    j['ac']=pd.to_datetime(j['Accepted date'],format='mixed',errors='coerce')
    return a,j,p

def analyze(a,j,p,scenario):
    valid=j[(j.t>=j.r)&(j.t<=j.o)&(j['Receipt Age Eligible']==1)].copy()
    valid['milestone']=valid.t
    neg=j[(j.t<j.r)&(j.r<=j.o)&(j['Receipt Age Eligible']==1)].copy()
    rev_ok=neg.v.between(neg.r,neg.o)
    acc_ok=neg.ac.between(neg.r,neg.o)
    if scenario=='Primary':
        added=neg.iloc[:0].copy()
        added['milestone']=added.t
    elif scenario=='Release date (zero)':
        added=neg.copy()
        added['milestone']=added.r
    elif scenario=='Revision only':
        added=neg[rev_ok].copy()
        added['milestone']=added.v
    elif scenario=='Revision + zero':
        added=neg.copy()
        added['milestone']=added.v.where(rev_ok,added.r)
    elif scenario=='Revision + acceptance':
        added=neg[rev_ok|acc_ok].copy()
        added['milestone']=added.v.where(rev_ok,added.ac)
    elif scenario=='Acceptance for all':
        added=neg[acc_ok].copy()
        added['milestone']=added.ac
    else: raise ValueError(scenario)
    h=pd.concat([valid,added])
    h['early']=(h.milestone-h.r).dt.days
    h['post']=(h.o-h.milestone).dt.days
    h['at']=h.milestone>h.s
    assert (h.early>=0).all() and (h.post>=0).all()
    assert (h.early+h.post==h.age).all()
    hs=h[h.succ]
    p=p.copy();p['early']=p.age
    b=pd.concat([h,p])
    b['myear']=np.where(b.fmt=='Preprint',b.o.dt.year,b.milestone.dt.year).astype(int)
    b['logage']=np.log1p(b.early)
    # Same annual publication-age quartiles as original script.
    for yr,g in j.groupby('year'):
        for q,side in [(0.25,'young'),(.75,'old')]:
            ix=g.index[g.age.le(g.age.quantile(q)) if q==.25 else g.age.ge(g.age.quantile(q))]
            h.loc[h.index.intersection(ix),'tail']=side
    Y=h[h['tail']=='young'];O=h[h['tail']=='old']
    gap=O.age.mean()-Y.age.mean()
    pre=O.early.mean()-Y.early.mean()
    m=sm.ols('early ~ C(fmt)+C(myear)+C(src)',b).fit(cov_type='HC3',use_t=True)
    k='C(fmt)[T.Preprint]'
    diff=m.params[k];lo,hi=m.conf_int().loc[k]
    # Original methodology regression uses PUBLICATION year, not milestone year.
    for col in ['model','disc']:
        counts=b[col].value_counts()
        b[col]=b[col].where(b[col].map(counts)>=5,'Other (pooled)')
    mb=['year','fmt','src','disc','model','ass','comp']
    formula='logage ~ '+' + '.join('C('+z+')' for z in mb)
    m2=sm.ols(formula,b).fit(cov_type='HC3',use_t=True)
    w2=m2.wald_test_terms(scalar=True).table
    human='C(ass)[T.Human]'
    cl=m2.conf_int().loc[human]
    d=dict(scenario=scenario, publication_n=len(a), negative_n=len(neg), added_n=len(added),
        journal_n=len(h), preprint_n=len(p), methodology_n=len(b),
        journal_median_early=h.early.median(), journal_mean_early=h.early.mean(),
        journal_median_post=h.post.median(), journal_mean_post=h.post.mean(),
        early_gt_post_n=int((h.early>h.post).sum()), early_gt_post_pct=100*(h.early>h.post).mean(),
        post_ge365_n=int((h.post>=365).sum()),
        successor_n=len(hs), successor_at_milestone_n=int(hs['at'].sum()),
        successor_at_milestone_pct=100*hs['at'].mean(),
        successor_at_publication_n=int(hs.after.sum()),
        already_succeeded_pct=100*hs['at'].sum()/hs.after.sum(),
        young_n=len(Y), old_n=len(O), young_median_early=Y.early.median(), old_median_early=O.early.median(),
        young_median_post=Y.post.median(), old_median_post=O.post.median(),
        age_gap=gap, early_gap=pre, post_gap=gap-pre, early_gap_pct=100*pre/gap,
        preprint_median=p.age.median(), preprint_adjusted_diff=diff, preprint_ci_low=lo, preprint_ci_high=hi,
        preprint_p=m.pvalues[k],
        assessor_omnibus_p=float(w2.loc['C(ass)','pvalue']),
        complexity_omnibus_p=float(w2.loc['C(comp)','pvalue']),
        human_adjusted_pct=100*np.expm1(m2.params[human]),
        human_ci_low=100*np.expm1(cl.iloc[0]), human_ci_high=100*np.expm1(cl.iloc[1]),
        human_p=m2.pvalues[human], methodology_r2=m2.rsquared,
        intermediate_p=m2.pvalues['C(comp)[T.Intermediate]'],complex_p=m2.pvalues['C(comp)[T.Complex]'])
    return d

def main():
    allrows=[]; audits=[]; pubs=[]
    scenarios=['Primary','Release date (zero)','Revision only','Revision + zero','Revision + acceptance','Acceptance for all']
    for version in ['November 29 CSV as supplied']:
        a,j,p=prepare()
        neg=j[(j.t<j.r)&(j.r<=j.o)&(j['Receipt Age Eligible']==1)].copy()
        audit=neg[['Record key','ID','DOI','model','r','t','v','ac','o','age','succ','after']].copy()
        audit['receipt_age']=(neg.t-neg.r).dt.days
        audit['revision_age']=(neg.v-neg.r).dt.days
        audit['acceptance_age']=(neg.ac-neg.r).dt.days
        audit['version']=version;audits.append(audit)
        for s in scenarios:
            d=analyze(a,j,p,s);d['version']=version;allrows.append(d)
        for year,g in [('Overall',a),*a.groupby('year')]:
            succ=g[g.succ]
            pubs.append(dict(version=version,year=year,n=len(g),median=g.age.median(),q75=g.age.quantile(.75),q90=g.age.quantile(.9),mean=g.age.mean(),successor_n=len(succ),after_n=int(succ.after.sum())))
    results=pd.DataFrame(allrows)
    results.to_csv(P/'receipt_sensitivity_results.csv',index=False)
    pd.concat(audits).to_csv(P/'negative_receipt_age_audit.csv',index=False)
    pd.DataFrame(pubs).to_csv(P/'publication_age_date_check.csv',index=False)
    print(results.to_string(index=False))
if __name__=='__main__':
    main()
