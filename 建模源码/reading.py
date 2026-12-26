"""图书馆南立面和东边小径。根据两个角度的校园相册刻画开间、门斗和弧形廊架。"""
from finishes import *

mat('棕铜门框','694939',rough=.42,metal=.42)
mat('廊架杆','824735',rough=.5,metal=.27)
mat('馆门雨篷','856049','granite.jpg',2.13,.39,.16)
mat('廊架木板','b18858','chalk.jpg',.92,.64)
mat('廊架支座','533f38','granite.jpg',1.15,.59,.15)
mat('窄窗','26343a',rough=.26,metal=.109,kind='glass')
mat('西翼暖灰屋面','c7b9aa','grey_plaster.jpg',4.528,.911,norm=.224)
mat('馆翼屋面收边','9f9993','chalk.jpg',3.361,.684)
mat('外挑托板','e4e0d6','chalk.jpg',1.093,.793)
mat('阅览室屋面','575350','bitumen.jpg',12.71,.94,norm=.232)

# Keep the two L-shaped wings, the high west stair tower and the
# recessed northeast return independent of the arch and circular pond.
MAIN=(688.72,375.23,764.86,405.61)
ANNEX=(659.37,391.19,688.57,445.62)
STAIR=(674.84,375.18,684.59,391.26)

def library_blocks(glazing):
    x1,y1,x2,y2=MAIN
    w=(x2-x1)*S;d=(y2-y1)*S
    h=15.67;fh=3.8
    with group(label(4),ACA,*P((x1+x2)*.5,(y1+y2)*.5)):
        foundation(0,0,w,d,h)
        library(w,d,h,fh)
        rect('阅览室屋面',0,0,w-.272,d-.24,h+.232,.961)
        # Low, individual laps on the flat waterproof covering.
        for j in range(1,11):
            box('檐板暗边',w*(j/11-.5),0,h+.233,.023,d-.33,.011,.732)
        for y in (-3.161,1.581,4.729):
            box('檐板暗边',0,y,h+.234,w-.364,.016,.011,.796)
        # A second perforated strip runs along the northern edge.
        with at(0,-d/2,0,pi):
            for i in range(10):
                x=(i-4.5)*(w-.66)/10
                for k in range(4):
                    glazing(x,.011,k*fh+.965,2.224,2.189,'plain',i in (2,7) and k in (1,3))
            for i in range(39):
                x=(i/38-.5)*(w-.372)
                box('瓷砖',x,.016,h+.494,.407 if i%10 else .651,.252,.749)
            box('檐口',0,.049,h+1.216,w+.038,.397,.178,base=True)
            box('瓷砖',0,.046,h-.112,w+.034,.281,.711)
            for i in (-1,0,1):
                col('空调机身',i*15.231,.18,.147,.057,15.998,10)
        for side in (-1,1):
            with at(side*w/2,0,0,-side*pi/2):
                box('瓷砖',0,-.047,15.693,d+.09,.311,.831,base=True)
                box('檐口',0,-.039,16.513,d+.095,.361,.137,base=True)
                col('空调机身',-side*(d/2-.231),.071,.298,.059,15.646,11)
                for h0 in (3.809,7.59,11.402,15.18):
                    box('外墙竖缝',-side*3.794,.013,h0,6.825,.054,.021)
                if side==1:
                    for k in range(4):
                        glazing(-3.697,.014,1.113+3.8*k,1.554,2.128)
                    box('板岩',-1.153,.051,.638,.894,.121,.429)
    # East stair enclosure, set back from the main row of reading-room windows.
    with group('04  图书馆东北梯塔',ACA,*P(768.66,383.14)):
        foundation(0,0,3.995,7.563,16.138)
        rect('阅览室屋面',0,0,3.702,7.281,16.38)
        with at(1.998,0,0,-pi/2):
            for k in range(4):
                glazing(.832,.011,k*3.801+.715,2.631,2.313,'stair')
                glazing(-1.817,.006,k*3.801+1.183,.971,1.839,'plain')
            col('空调机身',-3.469,.123,.061,.064,16.243,11)
        with at(0,3.782):
            for k in range(4):glazing(.037,.004,k*3.801+.873,1.857,2.276,'plain')
        with at(0,-3.782,0,pi):
            for k in range(4):glazing(0,.006,k*3.796+1.197,1.216,1.862,'plain')
    # Quiet low wing. The long courtyard side has large full-height panes on
    # the lower level. The far side is seen through trees from the court walk.
    a,b,c,e=ANNEX
    w=(c-a)*S;d=(e-b)*S
    with group('04  图书馆西翼',ACA,*P((a+c)*.5,(b+e)*.5)):
        foundation(0,0,w,d,7.569)
        for s in (-1,1):
            with at(w*.5*s,0,0,-s*pi/2):
                width=(d-.762)/7
                for j in range(7):
                    x=(j-3)*width
                    glazing(x,.008,4.423,1.779 if s>0 else 2.097,2.209,'plain')
                    glazing(x,.008,.686,2.632 if s>0 else 2.19,2.653,'plain')
                    for u in (-1,1):
                        box('瓷砖',x+u*width*.497,.089,.397,.176,.221,6.968,grad=.806)
                    if s==1:
                        for u in seql(-1.226,1.226,13):box('铝',x+u,.192,.724,.016,.033,2.576,.745)
                for z in (3.466,3.732,7.396):
                    box('檐口',0,.042,z,d+.125,.251,.112,base=True)
        with at(0,-d/2,0,pi):
            for j in (0,1,2):
                for k in (0,1):glazing(-.692+2.87*j,.009,.942+3.637*k,1.784,2.013)
    west_annex(glazing)

def library(w,d,h,fh):
    # The first floor has a separate arcade and much wider glazing than the
    # reading rooms above. Place the entrance on the axis of the long pavement.
    rng=random.Random(433)
    # Joint spacing measured on both views of the south elevation.
    # The first wide return is solid, the eastern stair bay narrower.
    tower=w*.5-3.496
    pocket=tower-3.496
    y=d*.5
    left=-w*.5+1.927
    gap=(pocket-left)/4
    mid=(pocket+left)*.5
    # Paired wide lights and the two full-height slit lights make up each bay.
    sx=gap/9.57
    def pane(x,z,width,height,n=2,levels=(.218,.817),inset=.085,slit=False,tint=1.):
        low=x-width/2;high=x+width/2
        yp=y+inset
        wall('阴缝',low-.05,yp-.012,high+.05,yp-.012,z-.04,height+.087,.53)
        u=rng.randrange(4)/4;v=rng.randrange(4)/4
        wall('窄窗' if slit else '窗',low,yp,high,yp,z,height,tint,uvrect(.248,.248,u+.001,v+.001))
        for p in (low-.011,high+.011):
            box('窗框',p,yp+.021,z-.016,.048,.088,height+.057)
        for i in range(1,n):
            box('窗框',low+width*i/n,yp+.036,z,.054,.075,height)
        for m in (0.,*levels,1.):
            box('窗框',x,yp+.037,z+m*height-.021,width+.049,.071,.044)
        box('檐口',x,yp+.10,z-.082,width+.182,.26,.063,.94,base=True)
    # The opaque return lines up with the western stair and the end of the
    # ground-floor arcade. Thin expansion joints follow the through-bands.
    west=(left-w*.5)*.5
    box('瓷砖',west,y+.172,.036,1.926,.399,h+1.301,grad=.818)
    box('板岩',west,y+.201,.022,1.954,.419,.336)
    solid(west,y+.18,1.937,.403)
    for z in (.565,3.615,4.171,7.423,7.973,11.192,11.742,14.961,15.528,16.146):
        box('外墙竖缝',west,y+.372,z,1.917,.024,.037,.851)
    # The paired windows are set back behind projecting white tile strips.
    for j in range(4):
        m=left+(j+.5)*gap
        box('瓷砖',m,y+.147,3.636,gap-.064,.312,.357,grad=.74,base=True)
        for k in (1,2,3):
            z=k*fh
            box('瓷砖',m,y+.106,z+.086,gap-.033,.239,.671,.98,base=True)
            box('瓷砖',m,y+.108,z+2.931,gap-.034,.236,.994,.99,base=True)
            box('瓷砖',m,y+.123,z+.51,.482*sx,.249,2.612)
            for s in (-1,1):
                pane(m+s*1.596*sx,z+.813,2.52*sx,2.051,2,(.192,.795),tint=rng.uniform(.772,.987))
                box('瓷砖',m+s*3.128*sx,y+.139,z+.491,.419*sx,.292,2.693)
                pane(m+s*3.666*sx,z+.264,.688*sx,2.974,1,(.246,),.245,True)
                box('瓷砖',m+s*(gap*.5+4.026*sx)*.5,y+.178,z+.15,gap*.5-3.98*sx,.328,3.461)
        pane(m,.594,5.616*sx,2.853,4,(.762,),.065,tint=.83)
        for xx in seql(m-2.79*sx,m+2.79*sx,31):
            box('棕铜门框',xx,y+.166,.596,.023,.038,2.174,.87)
        for z in (.876,2.421,2.757):
            box('棕铜门框',m,y+.16,z,5.692*sx,.057,.025)
        for s in (-1,1):
            pane(m+s*3.318*sx,.579,.79*sx,2.868,1,(.762,),.067,tint=.767)
        for s in (-1,1):
            box('瓷砖',m+s*(gap*.5-.51*sx),y+.226,.044,.988*sx,.555,3.632,grad=.76)
            box('板岩',m+s*(gap*.5-.51*sx),y+.226,.023,1.045*sx,.586,.363)
        # The slit windows sit flush in the taller white piers.
        for s in (-1,1):
            p=m+s*gap*.5
            for z in (7.422,11.196,14.983):
                box('外墙竖缝',p,y+.347,z,.983*sx,.027,.03,.907)
        if j:
            box('阴缝',m-gap*.5,y+.367,.44,.069,.099,h-.464,.55)
            col('空调机身',m-gap*.5,y+.419,.427,.052,h-.248,9,.831)
            for zz in seql(.846,h-.336,8):
                col('铝',m-gap*.5,y+.419,zz,.068,.033,9)
    box('瓷砖',mid,y+.105,h-.378,pocket-left+.31,.419,.967,base=True)
    # The open slots run only along the left wing.
    length=pocket-left
    for j in range(4):
        for i in range(11):
            if j and i==0:continue
            x=left+j*gap+gap*i/10
            box('瓷砖',x,y+.077,h+.567,.351 if i%10 else .706,.386,.682)
    box('檐口',mid,y+.062,h+1.209,length+.44,.445,.171,base=True)
    # Upper entrance bay: narrow, dark vertical lights either side of paired
    # lights. Ribbed central window and open crown on four separate posts.
    with at(tower,y,0):
        box('瓷砖',0,.251,.02,6.988,.531,h+.628,grad=.82)
        for i in (-1,1):
            box('瓷砖',i*2.008,.58,3.78,.459,.485,h-2.464)
            box('瓷砖',i*3.274,.44,.041,.417,.391,h+.906)
            box('阴缝',i*3.019,.679,3.559,.06,.104,h-2.682)
            for t in (.46,2.069):
                box('瓷砖',i*1.927,t-1.736,h+.27,.295,.348,2.643)
        box('瓷砖',0,-.466,h+2.796,4.607,2.424,.966,base=True)
        box('檐口',0,-.456,h+3.751,4.713,2.509,.108)
        box('檐口',0,-.133,h+1.238,4.697,1.852,.122,base=True)
        box('瓷砖',0,.47,h-.472,6.588,.41,1.343)
        box('檐口',0,.502,h+.849,7.178,.596,.185,base=True)
        for k in [1,2,3]:
            z=k*fh
            # Pane helper takes coordinates in the building frame.
            with at(-tower,-y,0):
                pane(tower,z+.122,3.439,3.201,2,(.209,.416,.628,.837),.591,tint=.878)
                for s in (-1,1):
                    pane(tower+s*2.629,z+.118,.604,3.209,1,(.206,.803),.555,True)
            box('瓷砖',0,.548,z+3.36,6.654,.313,.489,.98,base=True)
            box('檐口',0,.661,z+3.802,6.711,.16,.057,base=True)
        # Slightly recessed doors, real handles, glazed transom and shallow
        # white canopy with three individual bronze characters as in photos 07–08.
        for s in (-1,1):
            box('瓷砖',s*3.57,.738,.056,.77,.622,3.441,grad=.734)
            box('板岩',s*3.57,.738,.032,.821,.66,.477)
            solid(s*3.57,.665,.761,.796)
        box('暗框',0,.558,.213,6.486,.161,2.996)
        wall('深窗',-3.094,.655,3.094,.655,.255,2.853,.79)
        for x in seql(-3.07,3.07,7):
            box('棕铜门框',x,.722,.223,.095,.139,2.92)
        for z,th in ((.217,.117),(2.49,.128),(3.079,.111)):
            box('棕铜门框',0,.72,z,6.318,.141,th)
        for i in range(6):
            x=(i-2.5)*6.14/6
            box('馆门雨篷',x,.729,.283,.965,.119,.276)
            box('老金',x,.799,.541,.96,.015,.015)
            box('丹漆',x,.664,1.437,.929,.013,.068)
            for j in (-1,0,1):
                box('老金',x+j*.201,.676,1.447,.043,.005,.044)
            a=x+(.421 if i%2==0 else -.421)
            for z in (.972,1.65):tube('铝',(a,.654,z),(a,.856,z),.018,N=7)
            tube('铝',(a,.853,.894),(a,.853,1.734),.021,N=9,caps=True)
        # The right-hand end returns down to the ground outside the doors.
        box('瓷砖',4.341,1.381,.034,.483,2.009,3.132,grad=.746)
        box('板岩',4.341,1.387,.027,.508,2.045,.315)
        solid(4.341,1.381,.495,2.018)
        box('板岩',0,1.326,3.092,9.127,2.163,.139,base=True)
        box('瓷砖',0,1.377,3.213,9.181,2.139,.858,base=True)
        box('檐口',0,1.375,4.036,9.237,2.217,.064,base=True)
        for z in (3.166,3.215):
            box('铝',0,2.452,z,9.184,.066,.036)
        for x,c in zip((-1.31,0,1.31),'图书馆'):
            sign(c,.883,.842,x,2.451,3.193,'bronze',depth=.043)
        for i in (-1,0,1):
            col('路灯',i*2.063,1.822,3.081,.106,.033,12)
        solid(0,.341,6.998,.689)
        for i in (0,1):
            width=7.466-i*.376
            depth=1.849-i*.372
            z=.046+i*.092
            box('板岩',0,.436+depth/2,z,width,depth,.105)
            box('基石',0,.44+depth/2,z+.087,width+.048,depth+.028,.028)
            step(0,.436+depth/2,width+.043,depth+.029,z+.119)
            box('阴缝',0,.388+depth,z+.045,width,.134,.018)
        box('暗框',0,1.078,.258,3.168,.723,.018)
        for j in range(6):box('勒脚',0,.79+j*.112,.274,3.092,.028,.004)
    solid(mid,y+.194,length,.381)


def arbour():
    """The section sweeps a tapered, solid ribbon, with one globe at each bend."""
    pitch=4.19*S
    with group('图书馆东侧 · 白墙小门',GREEN,*P(769.38,414.29),pi/2):
        box('铺地',0,0,.052,1.846,2.872,.117)
        step(0,0,1.892,2.84,.17)
        box('灰泥',0,0,2.442,3.966,.368,1.064,grad=.882)
        # The gate plaque cannot be read from the film.
        for s in (-1,1):
            box('灰泥',s*1.597,0,.127,.793,.359,2.321,grad=.817)
            box('灰泥',s*1.013,0,.127,.418,.383,2.346,grad=.847)
            box('石阶青砖',s*1.394,0,.094,1.216,.471,.244)
            box('基石',s*1.398,0,.312,1.229,.452,.066)
            box('板岩',s*.799,0,.149,.095,.454,2.31)
            box('石灰',s*.867,0,.244,.099,.471,2.316)
            solid(s*1.331,0,1.427,.47,'wall')
            box('水榭乌木',0,.194*s,2.767,1.091,.052,.416,.741,base=True)
            for j in (-1,1):
                box('老金',0,.221*s,2.779+.198*j,1.037,.009,.016,.701)
                box('老金',.517*j,.224*s,2.772,.015,.011,.394,.709)
        box('板岩',0,0,2.401,1.774,.475,.083,base=True)
        box('石灰',0,0,3.399,4.173,.564,.117)
        for i in range(28):
            x0=-2.184+.156*i
            for s in (-1,1):
                def p(x,t):return (x,s*t*.477,3.721-.222*t+.104*(x/2.19)**6)
                face('琉璃瓦',[p(x0,0),p(x0+.156,0),p(x0+.156,1),p(x0,1)],t=.797)
                tube('亭檐黑灰',p(x0,0),p(x0,1.063),.051,.063,7,.791,True)
                tube('铜',p(x0,1.059),p(x0,1.113),.057,.049,7,.901,True)
            tube('亭檐黑灰',p(x0,0),p(x0+.156,0),.091,N=8)
        for s in (-1,1):
            tube('亭檐黑灰',(2.128*s,0,3.791),(2.254*s,0,3.964),.114,.058,7,caps=True)
    with group('图书馆东侧 · 弧形廊架与木凳',GREEN,*P(785.74,411.29)):
        half=3*pitch
        box('铺地',0,.971,.102,half*2+3.71,3.104,.076,.971)
        step(0,.971,half*2+3.71,3.104,.178)
        for j in range(11):
            box('路边',-half-1.769+j*1.556,.971,.178,.015,3.088,.003,.87)
        for s in (-1,1):
            box('路边',0,.971+1.553*s,.061,half*2+3.74,.086,.134,.83)
        cv=[]
        for t in seql(0,1,15):
            y=.062-.288*t*t*(3.-2.*t)
            z=.148+t*1.746
            cv.append((y,z,.201-.102*t))
        for t in seql(0,1,20)[1:]:
            a=pi-2.652*t
            cv.append((.537+.763*cos(a),1.894+.763*sin(a),.097-.0278*t))
        outline=[]
        for i,(y,z,r) in enumerate(cv):
            y1,z1,_=cv[max(i-1,0)]
            y2,z2,_=cv[min(i+1,len(cv)-1)]
            l=hypot(z2-z1,y2-y1)
            dy,dz=r*(z2-z1)/l,r*(y1-y2)/l
            w=.178-.057*min((z-.15)/2.35,1)
            outline.append([(-w,y-dy,z-dz),(w,y-dy,z-dz),(w,y+dy,z+dz),(-w,y+dy,z+dz)])
        for j in range(7):
            with at((j-3)*pitch):
                for i,(a,b) in enumerate(zip(outline,outline[1:])):
                    for q in range(4):
                        v=(q+1)%4
                        face('灰泥',[a[q],b[q],b[v],a[v]],t=.852 if i<2 else .974)
                face('灰泥',outline[-1][::-1])
                tube('廊架支座',(0,-.244,1.831),(0,.029,1.831),.069,.084,10,caps=True)
                oval('路灯',0,.083,1.831,.137,.137,.145,.989,16,10)
                solid(0,.014,.37,.439,'post')
                if j%3==0:
                    for s in (-1,1):
                        box('廊架支座',s*.907,.481,.149,.268,.361,.389)
                        box('铝',s*.907,.481,.496,.275,.377,.038)
                        for v in (.364,.609):col('铝',s*.907,v,.58,.012,.027,6)
                    for m in range(4):
                        box('廊架木板',0,.303+.113*m,.527,2.368,.102,.066,.902+.027*m,base=True)
                    solid(0,.48,2.356,.448,'bench')
        for y,z in [(-.187,1.645),(-.104,2.313),(.501,2.639),(1.055,2.406)]:
            tube('廊架杆',(-half-.217,y,z),(half+.217,y,z),.034,N=9,caps=True)


def west_annex(glazing):
    """Eight tall lights with a second, small upper sash on the south return."""
    with group('04  图书馆西翼 · 南端窗列',ACA,*P(673.97,445.62)):
        for i,x in enumerate(seql(-5.752,5.752,8)):
            box('阴缝',x,.017,3.983,.736,.05,2.882,.586)
            wall('深窗',x-.31,.055,x+.31,.055,4.071,2.312,.893+.043*(i%3))
            wall('深窗',x-.297,.054,x+.297,.054,6.513,.321,.968)
            for s in (-1,1):
                box('窗框',x+s*.328,.082,4.029,.049,.091,2.823)
                box('外挑托板',x+s*.389,.073,3.944,.08,.19,2.937)
            for z in (4.032,6.386,6.491,6.835):box('窗框',x,.097,z,.67,.055,.047)
            box('檐口',x,.125,3.918,.89,.263,.097,base=True)
            box('瓷砖',x,.068,6.914,.413,.142,.222)
        for k in range(7):
            box('阴缝',6.534,.021,4.297+.413*k,.271,.082,.183)
            box('暗框',6.534,.064,4.324+.413*k,.238,.04,.121)
        box('阴缝',0,.019,1.032,12.316,.037,1.769)
        for j in range(12):
            x=(j-5.5)*1.018
            wall('深窗',x-.509,.051,x+.509,.051,1.094,1.622,.77+.055*(j%4))
        for x in seql(-6.108,6.108,13):box('窗框',x,.081,1.044,.058,.12,1.727)
        for z in (1.06,2.18,2.701):box('窗框',0,.066,z,12.308,.107,.056)
        for z in (.94,3.486):
            box('檐口',0,.132,z,12.96,.328,.111,base=True)
        for s in (-1,1):
            col('空调机身',6.748*s,.114,.234,.061,7.389,9)
        # Shallow exposed slab over the eastern half of the lower windows.
        box('外挑托板',3.092,.645,3.064,6.584,1.361,.189,base=True)
        box('馆翼屋面收边',3.092,.663,3.249,6.601,1.369,.038)
        for x in (.157,6.097):
            box('瓷砖',x,.583,.134,.268,1.031,3.01)
            solid(x,.592,.273,1.078)
    ax,ay,bx,by=STAIR
    w=(bx-ax)*S;d=(by-ay)*S
    with group('04  图书馆西北转角',ACA,*P((ax+bx)*.5,(ay+by)*.5)):
        foundation(0,0,w,d,18.116)
        rect('阅览室屋面',0,0,w-.317,d-.312,18.355)
        foundation(w/2+1.016,0,2.054,d-.059,15.612)
        # On the south return the low wing obscures the bottom two floors.
        with at(0,d*.5):
            for k in (0,1):
                z=8.416+3.713*k
                glazing(.916,.012,z,.842,2.249,'plain')
                box('外墙竖缝',.903,.036,z+2.783,2.773,.103,.043)
                glazing(-.777,.012,z+.264,.759,1.872,'plain')
            glazing(0,.023,15.467,2.421,1.78,'plain')
            for side in (-1,1):col('空调机身',side*(w/2-.116),.138,7.554,.065,10.809,11)
            for x in (w/2+1.08,):
                for k in range(2):glazing(x,.004,8.076+k*3.772,1.665,2.771,'stair')
        with at(0,-d/2,0,pi):
            for k in range(4):glazing(-.227,.019,.854+3.814*k,1.853,2.546,'stair')
            glazing(-.227,.019,15.532,1.821,1.487,'plain')
        box('灰泥',w/2-.036,.048,15.821,.214,d+.039,2.548,grad=.891)
        box('檐口',w/2,.051,18.349,.28,d+.065,.126,base=True)


def forecourt():
    """The white sign band follows the old arc in the plan, offset from the pool."""
    with group('04  图书馆前 · 弧形柱廊',ACA):
        # Interpolate by distance so a glyph spacing never depends on the
        # curvature of the guide. Position the characters above head height.
        A=P(694.51,445.63);B=P(703.87,417.66)
        C=P(721.12,408.59);D=P(748.19,410.13)
        def path(t):
            p=mixv(A,B,t);q=mixv(B,C,t);r=mixv(C,D,t)
            a=mixv(p,q,t);b=mixv(q,r,t)
            x,y,_=mixv(a,b,t)
            return x,y,atan2(b[1]-a[1],b[0]-a[0])
        profile=[path(t) for t in seql(0,1,201)]
        lens=[0.]
        for p,q in zip(profile,profile[1:]):
            lens.append(lens[-1]+hypot(q[0]-p[0],q[1]-p[1]))
        length=lens[-1]
        def loc(f):
            s=f*length
            k=next((k for k in range(1,len(lens)) if lens[k]>=s),len(lens)-1)
            return mixv(profile[k-1],profile[k],(s-lens[k-1])/(lens[k]-lens[k-1]))
        def frame(f,z=0):
            x,y,a=loc(f)
            return at(x,y,z,a)
        # Continuous radius on both faces, with tile joints and a drip edge.
        def band(k,z,h,r,t=1.):
            def p(f,s,d):
                x,y,a=loc(f)
                return (x-s*r*sin(a),y+s*r*cos(a),z+d)
            for i in range(64):
                u=i/64;v=(i+1)/64
                for s in (-1,1):
                    a,b=(u,v) if s==1 else (v,u)
                    face(k,[p(a,s,0),p(b,s,0),p(b,s,h),p(a,s,h)],
                         uvrect(length/64/mats[k]['tile'],h/mats[k]['tile'],a*length/mats[k]['tile'],z),t)
                face(k,[p(u,1,h),p(v,1,h),p(v,-1,h),p(u,-1,h)],t=t)
                face(k,[p(u,-1,0),p(v,-1,0),p(v,1,0),p(u,1,0)],t=t*.86)
            for f,s in [(0,-1),(1,1)]:
                face(k,[p(f,s,0),p(f,-s,0),p(f,-s,h),p(f,s,h)],t=t)
        band('瓷砖',3.116,.992,.255)
        band('檐口',4.074,.071,.296)
        band('铝',3.106,.041,.263,.93)
        band('檐口',3.076,.046,.229,.93)
        with frame(.02):
            box('瓷砖',0,0,.127,.897,.614,3.989,grad=.81)
            box('基石',0,0,.102,.974,.67,.188)
            solid(0,0,.946,.651)
        for f in (.155,.29,.434,.566,.702,.838,.976):
            with frame(f):
                for x in (-.298,.298):
                    col('瓷砖',x,0,.164,.197,2.949,20)
                    col('檐口',x,0,3.025,.218,.077,20)
                    col('基石',x,0,.135,.217,.126,20,.942)
                    col('檐口',x,0,.247,.208,.061,20)
                box('板岩',0,0,.092,1.116,.587,.086)
                solid(0,0,1.012,.409)
        for j,ch in enumerate('知识改变世界阅读改变人生'):
            with frame(.129+.05775*j+(.05 if j>=6 else 0)):
                sign(ch,.925,.909,0,.258,3.147,'bronze',depth=.029)


def laboratory_stairs():
    """Curved-topped stair and open landings, visible behind the entrance in photo 08."""
    with group('05  实验楼西端 · 弧顶楼梯与敞廊',ACA,*P(784.39,392.91)):
        box('瓷砖',3.292,-4.062,.071,6.584,8.124,13.644,grad=.869)
        solid(3.292,-4.062,6.584,8.124)
        box('板岩',3.302,-4.066,.05,6.628,8.17,.417)
        # Profile of the curved wall. The blue stair window wraps over its roof.
        r=3.117;h=13.702
        def cap(a,y,add=.0):
            return (r-(r+add)*cos(a),y,h+(r+add)*sin(a))
        for i in range(18):
            a,b=i*pi/36,(i+1)*pi/36
            for y in (-8.124,.001):
                face('瓷砖',[(r,y,h),cap(a,y),cap(b,y)],t=.944)
            for y,z,m in [(-8.124,-5.766,'瓷砖'),(-5.766,-4.01,'深窗'),(-4.01,.001,'瓷砖')]:
                face(m,[cap(a,y),cap(a,z),cap(b,z),cap(b,y)])
            for y in [-5.764,-4.916,-4.007,.013]:
                tube('窗框',cap(a,y,.024),cap(b,y,.024),.032,N=5)
            if i%4==0:tube('铝',cap(a,-5.761,.027),cap(a,-4.006,.027),.036,N=6)
        box('瓷砖',4.843,-4.062,h-.026,3.472,8.124,r+.031)
        wall('深窗',-.035,-5.77,-.035,-4.01,.837,12.878)
        for y in (-5.764,-4.91,-4.007):box('窗框',-.05,y,.794,.09,.064,12.911)
        for z in seql(.884,13.672,10):box('铝',-.067,-4.861,z,.088,1.74,.048)
        for z in (3.808,7.535,11.248,14.967):
            start=cap(asin((z-h)/r),0)[0] if z>h else 0
            box('勒脚',(start+6.555)*.5,.023,z,6.566-start,.061,.055,.836)
        box('瓷砖',4.957,-2.734,16.806,3.14,5.17,1.03)
        for y in (-4.01,-1.563):
            box('暗框',3.367,y,16.998,.051,2.097,.57)
            for z in range(4):box('铝',3.285,y,17.046+z*.118,.136,2.073,.027,.794)
        col('空调机身',4.042,.147,.15,.124,17.986,12)
        col('支架',4.042,.147,18.136,.199,.117,14)
        for z in seql(.954,17.886,9):col('铝',4.042,.147,z,.15,.045,12)
        # Return panels along the north edge of the staircase and a short
        # closed connection to the recessed first classroom bay.
        with at(3.272,-8.124,0,pi):
            for i in range(4):
                z=.973+3.77*i
                wall('深窗',-1.257,.016,1.253,.016,z,2.182,.84)
                for x in (-1.271,0,1.264):box('窗框',x,.061,z,.056,.073,2.186)
                for h0 in (.016,1.538,2.154):box('窗框',0,.062,z+h0,2.574,.079,.053)
        foundation(7.553,.594,1.974,2.388,15.459,foot='楼脚拉毛')
        # Open stair landings project in front of the main building.
        with at(5.152,.483):
            box('瓷砖',-1.976,-1.511,.105,.54,3.186,16.59,grad=.814)
            box('瓷砖',1.84,-1.203,.126,.682,2.593,16.986,grad=.822)
            for z in (.154,3.884,7.614,11.344,15.074):
                box('瓷砖',0,1.221,z-.037,4.274,2.364,.239,.934,base=True)
                box('瓷砖',0,2.298,z,4.253,.271,1.016)
                box('檐口',0,2.311,z+1.008,4.277,.328,.071,base=True)
                box('瓷砖',-1.982,1.122,z,.166,2.354,1.038)
                box('檐口',-1.98,1.122,z+1.01,.223,2.418,.067,base=True)
            box('瓷砖',0,1.27,16.973,4.335,2.648,.352,.923,base=True)
            box('瓷砖',1.86,1.227,.193,.527,2.461,17.255,grad=.748)
            box('瓷砖',-1.974,.114,.152,.36,.384,17.112,grad=.816)
            box('瓷砖',0,-.078,15.35,4.432,.29,1.967)
            solid(0,1.212,4.288,2.429)
            for k in range(4):
                col('支架',-1.457,.427,1.167+k*3.73,.034,2.714,8)
                box('灰泥',0,.094,.637+k*3.73,2.87,.076,2.731,.694)
                wall('深窗',-.893,.157,1.276,.157,1.143+k*3.73,1.812,.68)
                for z in (1.161,2.46,2.948):box('窗框',.191,.181,z+k*3.73,2.181,.057,.073)
                for x in (-.79,.79):
                    box('铝',x,.162,.642+k*3.73,.074,.136,2.627)
