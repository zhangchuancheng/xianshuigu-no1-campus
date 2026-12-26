// Broken clusters and small crown variations keep the planting legible from overhead.
const palettes=[['#688F69','#91AD75','#A1BC84'],['#719361','#A5BB7A','#BCD08C'],['#50836F','#79A58A','#91B397'],['#6E9259','#96AE64','#A9BD75'],['#527A5E','#709660','#89AA74'],['#75996B','#A4BF86','#BAD195'],['#C98C84','#F0B7AB','#F5D2C2']]
put('<defs>')
for(let k=0;k<palettes.length;k++)for(let j=0;j<3;j++){
 const [dark,base,hi]=palettes[k]
 put('<g id="tree'+k+'_'+j+'">')
 el(1.2,2,9.85,9.55,'#335940','opacity=".19"')
 let outline=[]
 for(let m=0;m<18;m++){let a=m*Math.PI/9,r=between(8.5,10.2);outline.push([r*Math.cos(a),r*Math.sin(a)])}
 const d=path(outline)+'Z'
 pp(d,base,dark,.62)
 pp('M-9 -1Q-6 8 1 5Q7 7 8 -3Q13 4 5 8Q-7 13 -9 -1',dark,'none',0,'opacity=".60"')
 for(let i=0;i<5;i++){let a=2*Math.PI/5*i, r=between(2.4,5.6);cc(r*Math.cos(a)-1.0,r*Math.sin(a)-2,between(2.1,3.8),hi,'none',0,'opacity=".69"')}
 stroke('M-7 0Q-6 -5 -3 -5M-1 -6L1 -6.7',k==6?'#FFF7E0':'#FCFCEA',.56,'opacity=".57"')
 put('</g>')
}
put('</defs>')
function tree(x,y,r=5,t=null){
 const type=t===null?sample([0,1,2,3,4,5]):t
 put('<use href="#tree'+type+'_'+Math.floor(rand()*3)+'" transform="translate('+n(x)+' '+n(y)+') scale('+n(r/10)+') rotate('+n(between(-33,27))+')"/>')
}
function row(x1,y1,x2,y2,num,r=5,types=[0,1,2,3,4,5],jitter=0.9){
 for(let i=0;i<num;i++){
 let t=i/(num-1)
 tree(x1+(x2-x1)*t+between(-jitter,jitter),y1+(y2-y1)*t+between(-jitter,jitter),r*between(.86,1.18),sample(types))
 }
}
function grove(x,y,w,h,count,r=5,types=[0,1,2,3,4,5]){
 for(let i=0;i<count;i++)tree(x+rand()*w,y+rand()*h,r*between(.58,1.18),sample(types))
}
row(190,138,306,145,12,5,[0,2,4,5])
row(308,146,361,156,7,4.4,[0,2,4,5])
row(367,158,407,173,5,4.1,[1,0,2])
row(191,135,199,343,22,5)
row(249,222,438,222,21,3.8)
for(let [a,b,n] of [[259,299,5],[313,340,4],[358,414,6],[429,516,9]])row(a,272,b,272,n,4.5,[1,2,5])
row(250,294,253,345,6,5)
grove(249,300,57,38,34,5.7)
track(23)
row(317,335,428,335,12,6,[0,1,4,5],2)
row(450,335,522,335,8,6,[0,1,4,5],2)
for(let [a,b] of [[312,367],[376,429],[442,520]])line(a,345,b,345,'#70866E',1.51)
row(315,349,391,349,8,5.1,[0,1,4,5],2)
row(447,349,514,349,7,5.1,[0,1,4,5],2)
close()
row(526,275,872,321,43,5,[0,1,2,4])
row(647,306,763,316,16,4,[1,2,4])
row(223,418,226,674,24,6.4,[1,2,5])
grove(239,447,30,218,50,4.2,[0,1,5])
row(239,427,256,426,3,6)
row(224,405,220,351,6,4.1)
row(328,696,506,696,19,6.3,[2,4,0],2)
row(346,705,514,705,18,6.6,[4,5,3],2)
row(235,774,354,774,13,5.3)
grove(354,723,28,66,21,5.5)
row(386,793,504,793,15,5)
row(518,703,518,770,6,5)
row(527,379,527,455,8,5.25)
row(650,318,650,460,13,4.6,[1,4,2])
row(523,513,523,636,11,5.4,[1,2,4])
row(631,684,631,791,10,5)
row(935,421,935,474,5,3.54)
row(935,508,935,558,5,3.55)
row(935,606,935,648,4,3.56)
row(935,696,935,768,6,3.59)
row(663,790,775,790,10,5)
row(653,413,655,470,6,4.8)
row(662,470,706,471,6,4.8,[2,4,5])
row(745,410,746,421,3,3.5,[3,5,1])
row(765,406,765,471,7,5.3,[4,0,1])
grove(772,403,26,7,6,4.8)
grove(854,421,22,40,14,5.1)
grove(785,460,82,11,18,5.4)
row(790,467,847,467,7,4.9,[0,6,5,6])
grove(662,504,44,16,18,5.4)
grove(742,502,54,22,17,5.5)
grove(829,501,35,35,11,5)
row(823,551,869,551,5,5.6,[0,6,5])
row(743,552,801,552,8,5.2,[1,4,5])
grove(661,625,26,25,11,5)
grove(675,605,28,10,10,5)
row(728,605,801,606,9,4.5)
grove(736,612,52,31,17,5.7)
grove(827,609,43,40,19,5.8)
row(675,652,803,652,15,5.1,[0,1,3,6])
row(812,668,874,669,6,5,[0,2,3,5])
grove(730,687,46,17,18,6.3)
grove(806,688,54,36,23,6.2)
row(651,691,651,791,11,4.9,[1,4,5])
row(714.73,702,714.73,768,8,5.4,[2,1,6,0])
row(804,704,795,774,8,5,[5,0,4])
row(676,685,707,685,4,4,[4,2,3])
// Basketball walk and the openings onto the courts.
track(33)
for(const [y1,y2,num] of [[503,536,4],[546,580,4],[596,615,3],[626,649,3]]){
 rr(620,y1,8,y2-y1,'#669069',1.2)
 row(623.5,y1+2,623.5,y2-1,num,5.2,[0,1,5],.4)
}
row(657,502,657,556,6,6.1,[4,2,4],1.25)
row(657,609,657,650,5,6.4,[4,2,0],.6)
for(let z of [498,661])for(let x of [636.4,640,643.6])cc(x,z,.85,'#99917F')
close()
// Keep the two rows at the north arch registered to their independent
// controls. The collision rectangles already include the current edit.
const gardenSeed=seed
for(const code of ['N11','N12']){
 track(code)
 for(const index of data.layout[code].walls){
  const [x,y,a,b,,,kind]=data.walls[index]
  const [u,v]=layoutPoint(code,inverseEast(x),inverseSouth(y),true)
  if(kind==='hedge')rr(u-a/scale,v-b/scale,2*a/scale,2*b/scale,'#789664',.56,'#688459',.36)
  if(kind==='trunk')tree(u,v,4.62+1.67*a,sample([0,1,2,5]))
 }
 close()
}
seed=gardenSeed

