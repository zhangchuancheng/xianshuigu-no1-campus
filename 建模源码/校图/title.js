// Five crabapple petals. A small botanical reference, not a placement claim.
function blossom(x,y,scale,rot){
  start(x,y,rot);start(0,0,0,'style="transform:scale('+scale+')"')
  for(let j=0;j<5;j++){start(0,0,j*72)
   pp('M0 1C-10 -5 -10 -20 -3 -20Q-1 -20 0 -18Q2 -21 5 -19C11 -16 7 -4 0 1Z','#E99D98','#C96468',.59)
   pp('M0 0Q-4 -4 -5 -14 Q0 -8 3 -13Q3 -5 0 0Z','#F9C8BF');close()
  }
  for(let j=0;j<10;j++){start(0,0,j*36);line(0,0,1,-6,'#994743',.5);cc(1,-6,1,'#FBECBA');close()}
  cc(0,0,2.9,'#BC5753');close();close()
}
blossom(123,42,1.03,-8)
textAt('天津市咸水沽第一中学',162,53,28,800,'#163D3C','start','style="font-family:Noto Serif SC,SimSun,serif" letter-spacing="1.25"')
line(477,26,477,59,'#9DAE9D',1)
textAt('校园俯视示意图',499,49,18.4,620,'#45655F','start','letter-spacing="1"')
line(70,85,1110,85,'#C2CABB',1)
let legend=[['教学办公',c.study],['食宿生活',c.life],['文体活动',c.sport],['配套设施',c.service]]
for(let i=0;i<legend.length;i++){
 let [name,color]=legend[i],x=714+98*i
 cc(x,43,5.2,color)
 textAt(name,x+11,47.4,12.6,590,'#324E4D','start')
}
start(1040,161)
cc(0,0,31,'#FFFCF4','#B5BEB0',.8)
cc(0,0,22,'none','#BBCBBA',.55)
for(let j=0;j<16;j++){start(0,0,j*22.5)
 line(0,24,0,j%4===0?28:25.2,j%4===0?'#769083':'#BDCCBF',.85)
 close()}
pp('M0 -22L8 13L0 7L-8 13Z',c.deep,c.deep,1.15)
pp('M0 -19L6.4 10L0 5Z','#F7F5EB')
textAt('北',0,-38,13,700,c.deep)
textAt('南',0,49,11,600,c.light)
textAt('西',-45,4,11,600,c.light)
textAt('东',45,4,11,600,c.light)
close()
line(70,841,1110,841,'#B5C5B5',.9)
textAt('按校图、航拍及 2025 年春季卫星影像校正。绿化位置仅作示意。',97,868,11.7,500,'#526760','start')
// Four equal 25 m divisions use the same ground scale as the model.
start(548,867)
for(let i=0;i<4;i++)rr(i*25/scale,0,25/scale,5.42,i%2?'#F8F5E9':'#345650',0,'#345650',.87)
for(let d of [0,25,50,75,100]){
 line(d/scale,-1.57,d/scale,6.6,'#345650',.98)
 textAt(d===100?'100 米':String(d),d/scale,-4.25,10.5,600,'#365451')
}
close()
textAt('模型比例尺  ·  编号供校对位置使用  ·  非测绘图',1081,868,11.7,550,'#526760','end')
put('</svg>')
$('plan').innerHTML=sheet.join('')

