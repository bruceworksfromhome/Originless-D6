"""Intermediate-price candidate: 3/5/8 marginal. Equal total roster costs.
With one purchase save 1 per member, buy +6 HP on two of four. Three purchases
save 4 per member, buy +12 HP on each. No change to other stats."""
import json, concurrent.futures
from pathlib import Path
import originless_chain_test_v2_1 as t
N=120
for title,rng in [('Blade',0),('Rifle',18)]:
 t.add(f'{title} MidCombo1',rng=rng,combo=1,hp=24)
 t.add(f'{title} MidCombo3',rng=rng,combo=3,hp=30)
def cases():
 for title in ('Blade','Rifle'):
  for mode in ('open_group','strategic_group'):
   yield (f'{title} mid-price Combo1 vs Extra1',[title+' MidCombo1']*2+[title+' Combo1']*2,[title+' Extra1']*4,mode,{},N)
   for partners in (1,5):
    yield (f'{title} mid-price Combo3 vs Extra3',[title+' MidCombo3']*4,[title+' Extra3']*4,mode,{'partners':partners},N)
if __name__=='__main__':
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as pool:out=list(pool.map(t.job,cases()))
 print('DONE',len(out),sum(r['n'] for r in out))
 for x in out:print(x['case'],x['mode'],x['params'],x['wins'])
 Path(__file__).with_name('originless_chain_price_mid_results_v2_1.json').write_text(json.dumps({'candidate':'Combo marginal 3/5/8; equal roster total via HP reinvestment','trials':sum(r['n'] for r in out),'cases':out},indent=2))
