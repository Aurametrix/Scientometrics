"""Usage: python reproduce_figures.py path/to/recomputed_cohort.csv"""
import sys
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
out=Path(__file__).resolve().parent/'figures'; out.mkdir(exist_ok=True)
p=pd.read_csv(sys.argv[1],parse_dates=['r','o','s']); p=p[p.succ & (p.s>p.r)].copy(); p['year']=p.o.dt.year; p['interval']=(p.s-p.r).dt.days; p['ratio']=(p.o-p.r).dt.days/p.interval
s=p.groupby('year').agg(n=('ratio','size'),interval=('interval','median'),ratio=('ratio','median'))
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':160})
fig,ax=plt.subplots(figsize=(7,4)); ax.plot(s.index,s.ratio,'o-',color='#176b87',lw=2.5); ax.axhline(1,color='gray',ls='--',label='Successor release boundary'); ax.set(xticks=s.index,xticklabels=['2023','2024','2025','2026*'],ylabel='Median technological timescale ratio',ylim=(0,4.7)); ax.grid(axis='y',alpha=.2)
for y,row in s.iterrows(): ax.annotate(f'{row.ratio:.2f}\n(n={int(row.n)})',(y,row.ratio),xytext=(0,10),textcoords='offset points',ha='center',fontsize=10)
ax.legend(loc='lower right',frameon=False); fig.tight_layout(); fig.savefig(out/'timescale_ratio.png',bbox_inches='tight'); plt.close(fig)
fig,ax=plt.subplots(figsize=(7,4)); d=np.linspace(0,730,300)
for h,c in [(90,'#a64b3c'),(180,'#176b87'),(365,'#65834b')]: ax.plot(d,100*2**(-d/h),label=f'Half-life {h} days',lw=2,color=c)
ax.set(xlabel='Time before dissemination (days)',ylabel='Expected benefit retained (%)',ylim=(0,103),xlim=(0,730)); ax.grid(alpha=.18); ax.legend(frameon=False); fig.tight_layout(); fig.savefig(out/'payoff_decay.png',bbox_inches='tight'); plt.close(fig)
print(s)
