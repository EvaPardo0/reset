"""Construye docs/index.html con los dos idiomas a partir de i18n/. Uso: python3 i18n/build.py"""
import re,os,sys
H=os.path.dirname(os.path.abspath(__file__));R=lambda f:open(os.path.join(H,f),encoding='utf-8').read()
es=R('app.es.js');data=R('data.en.js').strip();ui=[l.split('⇒') for l in R('ui.txt').split('\n') if l.strip()]
data=re.sub(r"(?<=[A-Za-z])'(?=[a-z])","’",data)
a=es.index('const ME=[');b=es.index('// Plans. a area') if 0 else es.index('const cp=o=>JSON')
OLD=re.search(r'^const OLD=.*$',es,re.M).group(0)
seg=es[a:b];i0=seg.index(OLD);i1=seg.index('// Big goals ready to pick')
# lo que hay entre las listas es código y no cambia
code=seg[i0:i1]
g=data.index('const GT=');en=es[:a]+data[:g]+code+data[g:]+'\n'+es[b:]
for x,y in sorted(ui,key=lambda p:-len(p[0])):
    n=en.count(x)
    if not n:print('NO ESTÁ:',x[:90])
    en=en.replace(x,y)
if __name__=='__main__':
    import subprocess,json
    # parejas inglés/español de los textos que la app copia en los datos de la usuaria
    js='const F=c=>new Function(c+";const R=[];AR.forEach(a=>R.push(a.w0,a.w1,a.g,a.L.map(l=>l.s)));GT.forEach(t=>R.push(t.t,t.s));Object.entries(RN).forEach(([k,v])=>R.push(k,v[2].map(x=>x.split(\'|\'))));Object.values(RT).forEach(v=>R.push(v[0],v[3]||[]));PL.forEach(p=>R.push(p.s));return{n:[AR.map(a=>a.k),PL.map(p=>p.a+p.t+p.e),GT.map(g=>g.a+g.s.length),Object.values(TT).map(t=>t.split(\'|\').length),LV.map(l=>l.o+l.x),Object.values(RT).map(r=>(r[3]||[]).length)],R:R.flat(9)}")();const[a,b]=JSON.parse(require("fs").readFileSync(0,"utf8")).map(F);if(JSON.stringify(a.n)!=JSON.stringify(b.n)||a.R.length!=b.R.length){console.error("LAS LISTAS NO CASAN");for(let i=0;i<a.n.length;i++)if(JSON.stringify(a.n[i])!=JSON.stringify(b.n[i]))console.error(i,JSON.stringify(a.n[i]),JSON.stringify(b.n[i]));process.exit(1)}console.log(JSON.stringify(a.R.map((x,i)=>[x,b.R[i]]).filter(([x,y])=>x&&x!=y)))'
    pre='const lo=i=>i;' if 0 else ''
    ed=en[a:en.index('const cp=o=>JSON')]
    r=subprocess.run(['node','-e',js],input=json.dumps([ed,es[a:b]]),capture_output=True,text=True)
    if r.returncode:sys.exit(r.stderr[-1500:])
    pares=json.loads(r.stdout)+[['Morning skincare','Skincare de mañana'],['Night skincare','Skincare de noche'],['Cleanser','Limpiador'],['Moisturizer','Crema'],['Sunscreen','Protector solar'],['Serum','Sérum']]
    out=R('shell.html').replace('%%ES%%',es).replace('%%EN%%',en).replace('%%MAP%%',json.dumps(pares,ensure_ascii=False)).replace('%%TX%%',R('tx.js'))
    open(os.path.join(H,'..','docs','index.html'),'w',encoding='utf-8').write(out)
    t=en[:a]+en[a+len(data):]
    left=[l for l in re.findall(r">([^<>{}$`]{3,})<|'([^'\n]{3,60})'",re.sub(r'/\*.*?\*/|^\s*//.*$','',en,flags=re.S|re.M))]
    W=re.compile(r"[áéíóúñ¿¡«»]|\b(el|la|los|las|una|un|que|para|tu|tus|mi|mis|con|por|hoy|ya|día|mes|año|hecho|hecha|otra|otro|quitar|guardar|empezar|ver|cada|sin)\b",re.I)
    for l in left:
        s=(l[0] or l[1]).strip()
        if W.search(s) and not re.match(r'^[a-z]+( [a-z]+)*$',s):print('ESPAÑOL?',s[:110])
    print('en',len(en),'es',len(es),'html',len(out))
