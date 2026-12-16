"""Matched-cost Combo pricing follow-up. Synthetic same-weapon units, body HP offsets
using 2 internal points per additional 6 HP. Costs not automatically accepted."""
import json, concurrent.futures
from pathlib import Path
import originless_chain_test_v2_1 as t
N=120
# Base Combo and Extra have same profiles. Candidate marginal 2/3/5 saves 2 or 10
# vs 4/6/10; spend savings in HP, which is a conservative tangible body alternative.
for title,rng in [('Blade',0),('Rifle',18)]:
 for n,delta in [(1,2),(3,10)]:
  t.add(f'{title} DiscountCombo{n}',rng=rng,combo=n,hp=18+delta//2*6)
def cases():
 for title in ('Blade','Rifle'):
  for mode in ('open_group','strategic_group'):
   for n in (1,3):
    for partners in (1,5) if n==3 else (1,):
     yield (f'{title} reduced-price Combo{n} vs Extra{n}',[f'{title} DiscountCombo{n}']*4,[f'{title} Extra{n}']*4,mode,{'partners':partners},N)
   # Join on extra roots only, mixed specialization, not recursively on combo.
   for join in ('standard','extra'):
    yield (f'{title} mixed Combo1/Extra1 vs Extra1 {join}',[title+' Combo1']*2+[title+' Extra1']*2,[title+' Extra1']*4,mode,{'join':join},N)
if __name__=='__main__':
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as pool:
  out=list(pool.map(t.job,cases()))
 print('DONE',len(out),sum(r['n'] for r in out))
 for x in out:print(x['case'],x['mode'],x['params'],x['wins'])
 Path(__file__).with_name('originless_chain_price_results_v2_1.json').write_text(json.dumps({'candidate':'Combo marginal 2/3/5; HP reinvestment; mixed timing','trials':sum(r['n'] for r in out),'cases':out},indent=2))
