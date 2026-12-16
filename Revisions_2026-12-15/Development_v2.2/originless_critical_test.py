import originless_sim as b
import originless_range_test as rt
import collections,json,concurrent.futures
s=rt.s.replace('hit=acc>=4+max','hit=(self.auto_six and self.last_roll>=7) or acc>=4+max')
s=s.replace('if d!=6:return n','if d!=6:self.last_roll=n;return n')
s=s.replace('if self.roll()+u.p.a-self.penalty(u,dist(u.pos,(*q,self.h.get(q,0))))+u.aimed>=4+w[2]:','if self.roll()+u.p.a-self.penalty(u,dist(u.pos,(*q,self.h.get(q,0))))+u.aimed>=4+w[2] or (self.auto_six and self.last_roll>=7):')
ns=dict(rt.ns);exec(s,ns);Game=ns['Game']
def run(job):
 name,mode,a,c,v,crit=job
 wins=[0,0,0];stats=collections.Counter();rounds=0
 for i in range(20):
  g=Game(a,c,mode,61215+i,variant=v);g.auto_six=crit;w,r=g.run();wins[w]+=1;stats.update(g.stat);rounds+=r
 return dict(case=name,variant=v,auto_six=crit,wins=wins,costs=[b.cost(a),b.cost(c)],stats=dict(stats),rounds=rounds/20)
if __name__=='__main__':
 mixed=['rifle']*4+['guard']*4+['inf'];titan=['titan']+b.fill('guard',120-b.profiles['titan'].cost())
 cases=[('open infantry','open',b.fill('inf'),b.fill('rifle')),('group infantry','group',b.fill('inf'),b.fill('rifle')),('group wing','group',b.fill('wing'),b.fill('rifle')),('group sky','group',b.fill('sky'),mixed),('war titan','war',titan,mixed),('war hunters','war',b.fill('hunter'),titan)]
 jobs=[(*c,v,True) for c in cases for v in ('control','range','aim','restrictions','all')]+[(*c,'all',False) for c in cases]
 out=[]
 with concurrent.futures.ProcessPoolExecutor(max_workers=6) as ex:
  for rec in ex.map(run,jobs):
   out.append(rec);print(rec['case'],rec['variant'],rec['auto_six'],rec['wins'],flush=True)
 with open('/mnt/data/originless_critical_results.json','w') as f:json.dump(out,f,indent=2)
