"""Independent paired accuracy reaction probe. Not battlefield win simulation."""
import random,json
from pathlib import Path
R=random.Random(41212)
N=200000
def boom(first=None):
 f=R.randint(1,6) if first is None else first;s=f
 while f==6:
  f=R.randint(1,6);s+=f
 return s
rows=[]
for acc,defense in [(1,5),(3,2),(3,3),(5,2),(6,5)]:
 hit=0;crit=0;oldcancel=newcancel=oldcrit=newcrit=singlecancel=0
 for i in range(N):
  f=R.randint(1,6)
  old=boom(f)+acc;new=f+acc
  if f!=6 and new<4+defense:continue
  hit+=1;crit+=f==6
  df=R.randint(1,6);d=boom(df)+defense
  oldcancel+=d>old;newcancel+=d>new;singlecancel+=df+defense>new
  if f==6:oldcrit+=d>old;newcrit+=d>new
 rows.append(dict(acc=acc,defense=defense,n=N,hit=hit,critical=crit,old_cancel=oldcancel,new_cancel=newcancel,single_cancel=singlecancel,old_critical_cancel=oldcrit,new_critical_cancel=newcrit))
Path(__file__).with_name('originless_accuracy_reaction_probe_results.json').write_text(json.dumps(rows,indent=2))
for x in rows:print(x['acc'],x['defense'],*[round(100*x[k]/x['hit'],1) for k in ['old_cancel','new_cancel','single_cancel']],*[round(100*x[k]/x['critical'],1) for k in ['old_critical_cancel','new_critical_cancel']])
