// On-roof labels identify the structure. Callouts keep the smallest footprints unobscured.
const labelColors=[c.study,c.life,c.sport,c.service,c.pink]
function category(id){return id<=10?0:id<=20?1:id<=27?2:id===33?4:3}
function leader(points,col=c.light){
 const d=path(points)
 stroke(d,'#FDFCF4',3.7);stroke(d,col,1)
 cc(points[0][0],points[0][1],2.45,col,'#FFFEF5',.9)
}
const autoLabels=[]
function tag(id,name,x,y,opt={}){
 const {size=14,color=labelColors[category(id)],style='direct',lo=null}=opt
 const r=(opt.r||10.1)
 // Keep callout text readable next to the map. The leader follows its
 // feature. Direct labels translate and remain upright through a rotation.
 if(opt.to){
  const a=opt.to[0]
  leader([layoutPoint(id,...a),...opt.to.slice(1)],color)
 }else if(id!==31){[x,y]=layoutPoint(id,x,y)}
 labelViews[id-1][1]=x
 labelViews[id-1][2]=y
 const len=Array.from(name).reduce((a,v)=>a+(/[\x00-\x7F]/.test(v)?(v===' '?0.23:0.665):1),0)*size
 const width=2*r+3.4+len
 const startX=x-width/2
 autoLabels.push(id)
 start(startX,y,0,'data-label="'+id+' '+name+'"')
 const banner=style==='banner',hi=style==='hi'
 if(banner||hi)rr(-3,-r-2.6,width+8.8,r*2+5.2,hi?'#FFF3EC':'#FFFDF7',r+2.6,hi?c.pink:'#B8CABB',hi?1.1:.58)
 cc(r,0,r,color,'#FFFDF3',1.05)
 textAt(String(id).padStart(2,'0'),r,3.48,10.1,700,'#FFFFFF','middle',digitFont)
 textAt(name,2*r+3.4,size*.346,size,700,hi?color:'#142F30','start',halo('#FFFDF5',2.65))
 close()
}
function place(t,x,y,size=12,color='#466459',weight=600){
 const feature={'足球场':23,'按划线推断':26,'用途待确认':32,'圆池':'N1','水池':'N4','白桥':'S6','圆形广场':'S1'}[t]
 if(feature){[x,y]=layoutPoint(feature,x,y)}
 start(x,y,0,'data-label="'+t+'"')
 textAt(t,0,size*.35,size,weight,color,'middle',halo('#FAF8ED',2.6))
 close()
}
tag(1,'教学楼 A 区',816.51,581.62,{size:15.4})
tag(2,'教学楼 B 区',855.8,762.4,{size:13.87})
tag(3,'教学楼 C 区',281,734,{size:13.1})
tag(4,'图书馆',726.79,389.7)
tag(5,'实验楼',858.91,393.13)
tag(6,'阶梯教室',715,514,{style:'banner',size:13.25,to:[[700,549],[700,537],[715,527]]})
tag(7,'行政楼',962,431,{to:[[907,443],[928,443],[944,431]]})
tag(8,'北侧办公楼',972.5,513,{size:13,to:[[907,536.8],[923,536.8],[940,513]]})
tag(9,'南侧办公楼',972.5,646,{size:13,to:[[897.34,626.3],[923,626.3],[940,646]]})
tag(10,'信息中心',969,711,{to:[[897.42,718],[928,718],[944,711]]})
tag(11,'一号宿舍',488,312.15,{size:13.15})
tag(12,'二号宿舍',406.5,250.2,{size:13.15})
tag(13,'三号宿舍',383.45,312.35,{size:13.35})
tag(14,'四号宿舍',302.05,250.45,{size:13.15})
tag(15,'五号宿舍',154,282.62,{size:13.2,to:[[220.08,282.62],[185,282.62]]})
tag(16,'食堂',580,356,{size:14.1})
tag(17,'学生洗浴中心',516,231.5,{size:13.15,to:[[490.57,207.26],[490.57,219.1],[512,229]]})
tag(18,'教师公寓',320,146.5,{size:13.2,to:[[327.85,187.8],[327.85,156]]})
tag(19,'食堂和物业宿舍',162,201,{size:13.1,to:[[271.73,166.8],[197.91,138.7],[164,193]]})
tag(20,'仓库',383.81,182.85,{size:13})
tag(21,'艺术厅',573,447)
tag(22,'体育馆',584,717,{size:12.7,r:9.8})
tag(23,'田径场',414,488,{size:15.5,style:'banner'})
place('足球场',414,563,13,'#245838',700)
tag(24,'看台',214,535,{to:[[286,535],[246,535]]})
tag(25,'篮球场',573,572,{size:14.2,style:'banner'})
tag(26,'网球场',676.16,725.1,{size:12.35,style:'banner'})
place('按划线推断',676.16,748.1,10.3,'#304F5B',560)
tag(27,'体育办公楼',255,401,{size:13.1,to:[[287.84,362.76],[271,375],[262,391]]})
tag(28,'泵房',150,366,{to:[[218.5,366],[170,366]],size:13})
tag(29,'变电设施（暂定）',780,303,{to:[[793.69,347.51],[793.69,322],[780,308]],size:12.6})
leader([layoutPoint(30,1013.46,615.837),[1025.1,615.837],[1025.1,554.78],[1031.6,550]],c.service)
tag(30,'传达室',1054,550,{to:[[1013.46,547.223],[1025.1,554.78],[1031.6,550]],size:13.2})
tag(31,'校门',1050,585,{size:15,style:'banner'})
tag(32,'南侧用房',444,750,{size:13.3})
place('用途待确认',444,773,11.1,'#705B45',600)
tag(33,'篮球场边小路',743,644,{style:'hi',size:13.35,to:[[640,624],[659,624],[692,644]]})
place('圆池',723,474,10.8)
place('水池',825,436,11.4,'#236569')
place('白桥',742,695.7,10.34,'#236569')
place('花园',820,527,11.6)
place('圆形广场',763,726,10.4)
start(1058,747,-77.5,'data-label="月牙河"');textAt('月 牙 河',0,5,15,660,'#316C74','middle','letter-spacing="3"');close()
start(1050,354,-75,'data-label="月牙河西路"');textAt('月牙河西路',0,3.8,11.6,550,'#526E6E','middle',halo('#F8F7EC',2)+' letter-spacing="2"');close()
close()
if(new Set(autoLabels).size!==33||!autoLabels.every((k,i)=>k===i+1))throw Error('Number sequence')

