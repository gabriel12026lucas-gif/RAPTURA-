from pathlib import Path
import sys

p = Path(sys.argv[1] if len(sys.argv) > 1 else "app/src/main/assets/index.html")
s = p.read_text(encoding="utf-8")
applied = []

def rep(old, new, label):
    global s
    count = s.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected 1 match, got {count}")
    s = s.replace(old, new)
    applied.append(label)

rep(
"function item(x,z,t,i){const m=piv(S,x,.6,z);\n if(t=='w'){const g=gun(i);g.scale.setScalar(1.3);m.add(g);part(UG,W[i].col,.7,.03,.7,0,-.45,0,m)}\n else if(t=='gel'){part(CY,0x9fe4ff,.28,.36,.28,0,0,0,m);part(SG,0xffffff,.28,.24,.28,0,.18,0,m);part(SG,0x2563d9,.28,.24,.28,0,-.18,0,m);part(CY,0x2563d9,.3,.06,.3,0,0,0,m)}\n else if(t=='med'){box(.6,.45,.45,0xf4f4ff,0,0,0,m,.2);box(.34,.1,.47,0x22d37a,0,0,0,m,.8);box(.1,.34,.47,0x22d37a,0,0,0,m,.8)}\n else if(t=='sh')mesh(new THREE.OctahedronGeometry(.36),0x4db8ff,0,0,0,m,.7);\n else box(.45,.3,.3,0xffc23d,0,0,0,m,.35);\n loot.push({m,t,i})}",
"function item(x,z,t,i){const m=piv(S,x,.6,z);\n if(t=='w'){const g=gun(i);g.scale.setScalar(1.3);m.add(g);part(UG,W[i].col,.7,.03,.7,0,-.45,0,m)}\n else if(t=='gel'){part(CY,0x9fe4ff,.28,.36,.28,0,0,0,m);part(SG,0xffffff,.28,.24,.28,0,.18,0,m);part(SG,0x2563d9,.28,.24,.28,0,-.18,0,m);part(CY,0x2563d9,.3,.06,.3,0,0,0,m)}\n else if(t=='med'){box(.6,.45,.45,0xf4f4ff,0,0,0,m,.2);box(.34,.1,.47,0x22d37a,0,0,0,m,.8);box(.1,.34,.47,0x22d37a,0,0,0,m,.8)}\n else if(t=='sh')mesh(new THREE.OctahedronGeometry(.36),0x4db8ff,0,0,0,m,.7);\n else box(.45,.3,.3,0xffc23d,0,0,0,m,.35);\n const netId=net&&net.host&&['med','sh','gel'].includes(t)?++net.it:null;loot.push({m,t,i,netId})}",
"item(): attach stable host IDs to health/shield/barrier drops")

rep(
" if(me.dead||state!='play'||ds>1.7)continue;let msg;\n  if(l.t=='gel')",
" if(me.dead||state!='play'||ds>1.7)continue;\n  if(l.netId!=null&&net&&!net.host){const can=l.t=='med'?me.hp<100:l.t=='sh'?me.sh<100:l.t=='gel'?me.gel<9:false;if(!can)continue;netSend({t:'take',id:l.netId});S.remove(l.m);loot.splice(n,1);continue}\n  let msg;\n  if(l.t=='gel')",
"lootTick(): request authoritative pickup from host")

rep(
" const a=actors.map(q=>{if(q.nid==null)q.nid=++net.n;return[q.nid,...arr(q.p),q.h.r.rotation.y,Math.max(0,Math.ceil(q.hp)),q.wi||0,(q.dead?1:0)|(q.air?2:0)|(q.rel?4:0),q.zombie?q.type:q.sk,q.team||0,Math.ceil(q.sh)]});\n netSend({t:'s',a,zr,w:wave,q:queue.length,sh:net.sh,ev:net.ev,fd:net.fd,rw:net.rw});net.sh=[];net.ev=[];net.fd=[];net.rw=0}",
" const a=actors.map(q=>{if(q.nid==null)q.nid=++net.n;return[q.nid,...arr(q.p),q.h.r.rotation.y,Math.max(0,Math.ceil(q.hp)),q.wi||0,(q.dead?1:0)|(q.air?2:0)|(q.rel?4:0),q.zombie?q.type:q.sk,q.team||0,Math.ceil(q.sh),Math.max(0,Math.floor(q.gel||0))]});\n const it=loot.filter(q=>q.netId!=null).map(q=>[q.netId,+q.m.position.x.toFixed(2),+q.m.position.z.toFixed(2),q.t]);\n netSend({t:'s',a,zr,w:wave,q:queue.length,sh:net.sh,ev:net.ev,fd:net.fd,rw:net.rw,it,pk:net.pk});net.sh=[];net.ev=[];net.fd=[];net.pk=[];net.rw=0}",
"netTick(): replicate support items and barrier count")

rep(
"function snap(d){const seen={};zr=d.zr;if(zmode){wave=d.w;queue.length=d.q}\n for(const[id,x,y,z,ry,hp,wi,f,kind,team,sh]of d.a){seen[id]=1;let a=id==net.id?me:net.map[id];",
"function snap(d){const seen={};zr=d.zr;if(zmode){wave=d.w;queue.length=d.q}\n for(const[id,x,y,z,ry,hp,wi,f,kind,team,sh,gel]of d.a){seen[id]=1;let a=id==net.id?me:net.map[id];",
"snap(): read replicated barrier count")

rep(
"  if(a==me){if(hp<me.hp){vg=.7;shake=.15}me.hp=hp;me.sh=sh}else{a.tp=[x,y,z];a.yaw=ry;a.hp=hp;a.air=f&2;a.rel=f&4;if(!a.zombie&&a.wi!=wi)setGun(a,wi)}\n  if(f&1)a.dead=true}\n for(const id in net.map)",
"  if(a==me){if(hp<me.hp){vg=.7;shake=.15}me.hp=hp;me.sh=sh;me.gel=gel||0}else{a.tp=[x,y,z];a.yaw=ry;a.hp=hp;a.sh=sh;a.gel=gel||0;a.air=f&2;a.rel=f&4;if(!a.zombie&&a.wi!=wi)setGun(a,wi)}\n  if(f&1)a.dead=true}\n if(zmode&&Array.isArray(d.it)){const got=new Set();for(const[id,x,z,t]of d.it){got.add(id);let l=loot.find(q=>q.netId===id);if(!l){item(x,z,t);l=loot[loot.length-1];l.netId=id}else{l.m.position.x=x;l.m.position.z=z}}for(let i=loot.length-1;i>=0;i--){const l=loot[i];if(l.netId!=null&&!got.has(l.netId)){S.remove(l.m);loot.splice(i,1)}}}\n for(const id in net.map)",
"snap(): materialize and reconcile host drops")

rep(
" d.fd.forEach(feed);if(d.rw)reward()}",
" d.fd.forEach(feed);for(const[who,id,t]of(d.pk||[]))if(who==net.id){banner(t=='med'?'+40 de vida':t=='sh'?'+50 de escudo':'+1 parede de silicone');sfx.loot()}if(d.rw)reward()}",
"snap(): show server-confirmed pickup feedback")

rep(
" else if(d.t=='get'){a.hp=Math.min(100,a.hp+(d.hp||0));a.sh=Math.min(100,a.sh+(d.sh||0))}}",
" else if(d.t=='get'){a.hp=Math.min(100,a.hp+(d.hp||0));a.sh=Math.min(100,a.sh+(d.sh||0))}\n else if(d.t=='take'){const l=loot.find(q=>q.netId===d.id&&['med','sh','gel'].includes(q.t));if(!l||l.m.position.distanceTo(a.p)>2.4)return;let ok=false;if(l.t=='med'&&a.hp<100){a.hp=Math.min(100,a.hp+40);ok=true}else if(l.t=='sh'&&a.sh<100){a.sh=Math.min(100,a.sh+50);ok=true}else if(l.t=='gel'&&(a.gel||0)<9){a.gel=Math.min(9,(a.gel||0)+1);ok=true}if(ok){S.remove(l.m);loot.splice(loot.indexOf(l),1);net.pk.push([a.nid,d.id,l.t])}}}",
"hostData(): validate and apply shared pickup once")

rep(
" net={peer:p,host:true,m,max:m[0]=='x'?2*m[1]:4,conns:[],n:10,sh:[],ev:[],fd:[],acc:0};",
" net={peer:p,host:true,m,max:m[0]=='x'?2*m[1]:4,conns:[],n:10,it:0,pk:[],sh:[],ev:[],fd:[],acc:0};",
"makeRoom(): initialize shared drop IDs and pickup confirmations")

p.write_text(s, encoding="utf-8")
print("Applied online support-drop synchronization:", ", ".join(applied))
