// Usage: node sim.js [fights per opponent=40] [profiles e.g. good,avg]   (needs playwright; GAME=path/to/game.html to test another build)
// tune.json overrides opponent fields, e.g. {"krampus":{"hp":250}}, so numbers can be tried before writing them into OPP.
// Bots: pro/good/avg/wind/masher; 'knows' = chance a bot recognises and punishes an opponent's trick.
// Headless play-tester: runs the real game logic at 60 ticks/s with a bot that plays like a human.
const {chromium}=require('playwright');
const N=+process.argv[2]||40, ONLY=process.argv[3], TUNE=JSON.parse(require('fs').readFileSync(__dirname+'/tune.json','utf8'));
(async()=>{const b=await chromium.launch();const p=await b.newPage();
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+require('path').resolve(process.env.GAME||__dirname+'/../../game/ho-ho-ko-v2.html')+'#test');await p.waitForTimeout(800);
const res=await p.evaluate(([N,ONLY,TUNE])=>{const H=__hh,dt=1/60;H.OPP.forEach(o=>Object.assign(o,TUNE[o.id]||{}));
const gauss=()=>{let u=0;for(let i=0;i<6;i++)u+=Math.random();return u-3}; // ~N(0,1)/sqrt2-ish
const mean=a=>(a[0]+a[1])/2;
// skill profiles: rt = reaction time, err = timing sd, slip = chance of a wrong/forgotten reaction
const PROF={
  pro:{knows:1,adapt:1,rt:.24,err:.06,slip:.05,idleJab:.8,windPunch:.0,mash:9},
  good:{knows:.85,rt:.30,err:.09,slip:.12,idleJab:1.2,windPunch:.0,mash:8},
  avg:{knows:.55,rt:.34,err:.11,slip:.2,idleJab:1.2,windPunch:.0,mash:7},
  wind:{knows:.5,rt:.28,err:.08,slip:.10,idleJab:.6,windPunch:1,mash:8}, // punches every non-red wind-up instead of dodging
  masher:{rt:.3,err:.1,slip:1,idleJab:99,windPunch:0,mash:8}};
function fight(i,pr){H.newFight(i,true);H.setScene('fight');const F=H.F();F.log=[];let t=0,plan=null,lastSt='',lastM=null,mashT=0,tmax=400;
  const bot={};
  while(t<tmax){t+=dt;const sc=H.scene();
    if(sc=='break'){H.nextRound();continue}
    if(sc!='fight')break;
    const o=F.o,p=F.p,d=F.d;
    if(F.phase=='kdS'){mashT-=dt;if(mashT<=0){H.fightAct('O');mashT=1/pr.mash}}
    if(F.phase=='end')break;
    if(F.phase=='fight'){
      // new wind-up seen?
      if(o.st=='wind'&&(lastSt!='wind'||o.m!==lastM||o.wt!==bot.wt)){bot.wt=o.wt;
        const sp=o.rage?(d.rageSp||1.3):1,est=mean(d.wind)*(o.m.red?1.2:1)*(o.combo?.6:1)/sp;
        bot.kw=(o.m.a=='throw'&&d.id=='sam'||o.m.a=='hug')&&Math.random()<(pr.knows||0);
        if(bot.kw)plan={at:t+pr.rt,act:'B'};
        else if(Math.random()<pr.slip)plan=pr.slip>=1?null:{at:t+pr.rt+Math.random()*.3,act:Math.random()<.5?'L':'H'};
        else if(!o.m.red&&pr.windPunch)plan={at:t+pr.rt,act:'H'};
        else plan={at:Math.max(t+pr.rt,t+est-.2+gauss()*pr.err),act:Math.random()<.5?'L':'R'}}
      if(o.st=='trick'&&lastSt!='trick'&&Math.random()<(pr.knows||0)){if(d.id=='gus'||d.id=='crackjaw')plan={at:t+pr.rt,act:'H'};else if(d.id=='krampus'&&p.stars>0)plan={at:t+pr.rt,act:'S'}}
      if(!plan&&bot.kw&&o.st=='wind'&&o.m.a=='hug'&&p.st=='idle')H.fightAct('B');
      if(!plan&&o.st=='stun')H.fightAct(p.stars>0&&p.st=='idle'?'S':'H');
      lastSt=o.st;lastM=o.m;
      if(!plan&&o.st=='wind'&&p.st=='idle'&&bot.dodged===o.wt)plan={at:t+pr.rt*.6,act:Math.random()<.5?'L':'R'};
      if(plan&&t>=plan.at){H.fightAct(plan.act);if(p.st=='dodge')bot.dodged=o.wt;if(p.st!='idle'&&p.st!='hurt'||plan.act=='H')plan=null}
      if(!plan&&o.st=='rec'){if(p.stars>0&&p.st=='idle')H.fightAct('S');else H.fightAct('H')}
      if(!plan&&o.st=='hurt')H.fightAct(Math.random()<.5?'H':'B');
      if(!plan&&o.st=='idle'&&p.tired<=0&&Math.random()<pr.idleJab*(pr.adapt?1-d.ctr:1)*dt)H.fightAct('B');
      if(pr.slip>=1&&p.st=='idle')H.fightAct(Math.random()<.5?'H':'B');
    }
    H.update(dt)}
  LOG.push(...F.log);return {win:F.res?F.res.win:null,how:F.res?F.res.how:'?',pkd:p_kd(F),okd:F.o.kd,rounds:F.round,time:(F.round-1)*60+(60-F.time)}}
function p_kd(F){return F.p.kd}
const out={};let LOG=[];
for(const [pn,pr] of Object.entries(PROF)){if(ONLY&&!ONLY.split(',').includes(pn))continue;out[pn]=[];
  for(let i=0;i<6;i++){const r=[];for(let n=0;n<N;n++)r.push(fight(i,pr));
    const L=LOG;LOG=[];const c={};L.forEach(e=>{const k=(e[0]=='dodge'?'dodged':e[0]=='block'?'blocked':'HIT')+(e[1]?' red':'')+(e[2]?' combo':'')+(e[3]?' ctr':'');c[k]=(c[k]||0)+1});const w=r.filter(x=>x.win).length;const avg=k=>(r.reduce((s,x)=>s+x[k],0)/N).toFixed(1);
    const how={};r.forEach(x=>{const k=(x.win?'W ':'L ')+x.how;how[k]=(how[k]||0)+1});
    out[pn].push(`${H.OPP[i].id.padEnd(9)} win ${String(Math.round(100*w/N)).padStart(3)}%  time ${avg('time').padStart(5)}s  santaKD ${avg('pkd')}  oppKD ${avg('okd')}  ${JSON.stringify(how)}`+(true?'\n     '+JSON.stringify(c):''))}}
return out},[N,ONLY,TUNE]);
for(const [k,v] of Object.entries(res)){console.log('== '+k);v.forEach(l=>console.log(l))}
console.log('errors',errs.slice(0,3));await b.close()})();
