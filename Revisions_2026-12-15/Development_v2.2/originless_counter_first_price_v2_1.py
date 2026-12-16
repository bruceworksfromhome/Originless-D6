"""Only first Counter purchase discounted: marginal 3/6/10; one point saved
per model regardless of number of purchases, +6 HP on two of four."""
import json,concurrent.futures
from pathlib import Path
import originless_chain_test_v2_1 as t
N=120
t.add('Blade FirstCounter3',counter=3,hp=24)
def cases():
 for mode in ('open_group','strategic_group'):
  for trigger in ('targeted','damage'):
   yield (f'Counter3 first-only discount vs Blade Extra3 {trigger}',['Blade FirstCounter3']*2+['Blade Counter3']*2,['Blade Extra3']*4,mode,{'trigger':trigger},N)
if __name__=='__main__':
 with concurrent.futures.ProcessPoolExecutor(max_workers=4) as p:r=list(p.map(t.job,cases()))
 print('DONE',sum(x['n'] for x in r))
 for x in r:print(x['case'],x['mode'],x['wins'])
 Path(__file__).with_name('originless_counter_first_results_v2_1.json').write_text(json.dumps({'candidate':'Counter marginal 3/6/10; equal roster costs; 1-charge identical to prior reduced price','trials':sum(x['n'] for x in r),'cases':r},indent=2))
