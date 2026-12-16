"""Equal-roster price comparison: Counter 4/6/10 vs reduced 3/5/8.
Counter1 saves 1/model, +6 HP on two of four. Counter3 saves 4/model,
+12 HP each. Melee-only Counter and ranged opposing weapon tests."""
import json,concurrent.futures
from pathlib import Path
import originless_chain_test_v2_1 as t
N=120
for n,hp in [(1,24),(3,30)]:t.add(f'Blade MidCounter{n}',counter=n,hp=hp)
def cases():
 for mode in ('open_group','strategic_group'):
  for n in (1,3):
   for trigger in ('targeted','damage'):
    for opponent in ('Blade','Rifle'):
     yield (f'Counter{n} original vs {opponent} Extra{n} {trigger}',['Blade Counter'+str(n)]*4,[opponent+' Extra'+str(n)]*4,mode,{'trigger':trigger},N)
     a=['Blade MidCounter1']*2+['Blade Counter1']*2 if n==1 else ['Blade MidCounter3']*4
     yield (f'Counter{n} reduced vs {opponent} Extra{n} {trigger}',a,[opponent+' Extra'+str(n)]*4,mode,{'trigger':trigger},N)
if __name__=='__main__':
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as p:r=list(p.map(t.job,cases()))
 print('DONE',len(r),sum(x['n'] for x in r))
 for x in r:print(x['case'],x['mode'],x['wins'])
 Path(__file__).with_name('originless_counter_price_results_v2_1.json').write_text(json.dumps({'candidate':'Counter marginal 3/5/8; equal tariff for same weapon, ranged opponent has more expensive delivery, cross-weapon comparison not equal budget','trials':sum(x['n'] for x in r),'cases':r},indent=2))
