// Diagram coordinates follow the overhead reference. The page is a single north-up plate.
let sheet=[]
const put=s=>sheet.push(s),n=f=>Math.round(f*100)/100
const c={paper:'#FCFAF3',ink:'#1A373A',light:'#52716F',deep:'#174F4B',study:'#126158',life:'#98541E',sport:'#235F86',service:'#526069',pink:'#B7404D',pool:'#79BDBD'}
const start=(x=0,y=0,rot=0,extra='')=>put('<g transform="translate('+n(x)+' '+n(y)+')'+(rot?' rotate('+rot+')':'')+'" '+extra+'>')
const close=()=>put('</g>')
const pp=(d,fill='none',stroke='none',w=1,attrs='')=>put('<path d="'+d+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+w+'" '+attrs+'/>')
const rr=(x,y,w,h,fill,rx=0,stroke='none',sw=1,attrs='')=>put('<rect x="'+n(x)+'" y="'+n(y)+'" width="'+n(w)+'" height="'+n(h)+'" rx="'+rx+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'" '+attrs+'/>')
const cc=(x,y,r,fill,stroke='none',sw=1,attrs='')=>put('<circle cx="'+n(x)+'" cy="'+n(y)+'" r="'+n(r)+'" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+sw+'" '+attrs+'/>')
const el=(x,y,rx,ry,fill,attrs='')=>put('<ellipse cx="'+n(x)+'" cy="'+n(y)+'" rx="'+n(rx)+'" ry="'+n(ry)+'" fill="'+fill+'" '+attrs+'/>')
const path=(pts)=>'M'+pts.map(p=>p.map(n).join(' ')).join('L')
const line=(x1,y1,x2,y2,color,w=1,att='')=>pp('M'+[x1,y1].map(n).join(' ')+'L'+[x2,y2].map(n).join(' '),'none',color,w,att)
const stroke=(d,color,w=1,att='')=>pp(d,'none',color,w,att)
const textAt=(z,x,y,size=13,weight=600,color=c.ink,align='middle',opts='')=>put('<text x="'+n(x)+'" y="'+n(y)+'" text-anchor="'+align+'" font-size="'+size+'" font-weight="'+weight+'" fill="'+color+'" '+opts+'>'+z+'</text>')
const halo=(color,w)=>'paint-order="stroke" stroke-linejoin="round" stroke="'+color+'" stroke-width="'+w+'"'
const digitFont='style="font-family:Arial,sans-serif"'
function track(id){
 const code=String(id).padStart(2,'0')
 const obj=data.layout[code], [u,v]=obj.pivot, [e,north,angle]=obj.delta
 put('<g data-assembly="'+code+'" transform="translate('+n(e/scale)+' '+n(-north/scale)+') rotate('+n(angle)+' '+n(u)+' '+n(v)+')">')
}
let seed=1729
function rand(){seed=(Math.imul(1664525,seed)+1013904223)>>>0;return seed/4294967296}
const between=(a,b)=>a+(b-a)*rand()
const sample=a=>a[Math.floor(rand()*a.length)]
const boundary='M179.93 129.6 L306.1 139.04 L357.8 148.9 L419 171.89 L511.28 188.58 L531.92 187.92 L531.1 248.97 L663.88 278.49 L769.96 296.76 L949 313 L949 334 L968 345 L992 366 L1007 381 L1019.43 395 L1019.14 524 L1017.28 536.2 L1017.28 627.1 L958.24 799.68 L216.4 799.68 L197 366 Z'
const river='M1194 153 L1019 940'
const esplanade='M1113 139 L1041 389 L1009 577 L974 855'
put('<svg xmlns="http://www.w3.org/2000/svg" viewBox="70 0 1040 886" width="1040" height="886" stroke-linecap="round" stroke-linejoin="round">')
put('<defs><clipPath id="grounds"><path d="'+boundary+'"/></clipPath><clipPath id="plate"><rect x="70" y="85" width="1040" height="756"/></clipPath>')
const hatch=(id,s,w,h,col,thick,base)=>put('<pattern id="'+id+'" patternUnits="userSpaceOnUse" width="'+w+'" height="'+h+'"><rect width="'+w+'" height="'+h+'" fill="'+base+'"/><path d="'+s+'" fill="none" stroke="'+col+'" stroke-width="'+thick+'"/></pattern>')
hatch('pavers','M0 0H8V8H0Z',8,8,'#DED7C8',.24,'#EDE7D8')
hatch('unknown','M-1 1L1 -1M0 6L6 0M5 7L7 5',6,6,'#BEB7A8',.75,'#EDEAE1')
hatch('turf','M-6 12L12 -6M4 20L20 4',14,14,'#D3DEC0',1,'#D9E2C7')
hatch('paleLines','M0 0V44H44',44,44,'#DCE3D7',.6,'#F3F4EA')
hatch('field','M0 0H160V14H0Z',160,28,'none',0,'#8DBA80')
put('<linearGradient id="aqua" x1="0" x2=".25" y1="0" y2="1"><stop stop-color="#B5DBD7"/><stop offset="1" stop-color="#93C6C8"/></linearGradient>')
put('<linearGradient id="paperFade" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#F7F6ED"/><stop offset="1" stop-color="#F7F6ED" stop-opacity="0"/></linearGradient>')
put('</defs>')
rr(70,0,1040,886,c.paper)
put('<g clip-path="url(#plate)">')

