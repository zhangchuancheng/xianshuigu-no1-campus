"""教学 A 区两面、图书馆西山墙与实验楼高低两翼。
用实拍中能数清的开间作为参照，屋顶未拍清的管线和出风口为示意。
"""
from finishes import *

mat('屋面沥青','4e4b4d','bitumen.jpg',11.483,.851,norm=.191)
mat('风帽铝板','c6c4b8','chalk.jpg',.741,.414,.341)
mat('圆窗洞口','373d46',rough=.373,kind='glass')

def ventilator(x,y,z,k=1):
    with at(x,y,z):
        box('板岩',0,0,0,1.116*k,.96*k,.186,base=True)
        box('风帽铝板',0,0,.188,.747*k,.73*k,.231)
        col('风帽铝板',0,0,.391,.263*k,.54*k,12,r2=.218*k)
        for v in (.423,.782,.91):
            col('铝',0,0,.39+v*.455*k,.269*k,.039,12)
        h=.374+.535*k
        col('阴缝',0,0,h,.285*k,.104,12,.548)
        for i in range(4):
            with at(a=i*pi/2):
                box('支架',.264*k,0,h+.067,.027,.033,.214)
        col('风帽铝板',0,0,h+.209,.446*k,.08,16)
        col('风帽铝板',0,0,h+.288,.441*k,.15,16,r2=.061)

def pipe(x,y,h,roof=True):
    col('空调机身',x,y,.291,.066,h-.27,10,.941)
    for z in seql(.446,h-.077,round(h/2)+1):
        col('铝',x,y,z,.081,.034,10)
        box('支架',x,y-.071,z,.061,.146,.027)
    if roof:
        tube('空调机身',(x,y,h-.031),(x,y-.206,h+.161),.066,N=10)
        tube('空调机身',(x,y-.206,h+.161),(x,y-.647,h+.161),.066,N=10)
    else:col('空调机身',x,y,h,.116,.127,12)
    tube('勒脚',(x,y,.321),(x,y+.139,.137),.076,N=10)
    tube('阴缝',(x,y+.122,.158),(x,y+.146,.126),.064,N=10,t=.46,caps=True)

def round_light(x,z,r):
    with at(x,0,z):
        tube('圆窗洞口',(0,.003,0),(0,.052,0),r,N=32,caps=True)
        for j in range(32):
            a,b=tau*j/32,tau*(j+1)/32
            for m,off,r0,th in [('窗框',.087,r-.021,.029),('檐口',.096,r+.054,.055)]:
                tube(m,(r0*cos(a),off,r0*sin(a)),(r0*cos(b),off,r0*sin(b)),th,N=6)
        box('塑钢',0,.065,-r+.028,.022,.038,1.97*r)
        box('塑钢',0,.065,.037,1.948*r,.035,.022)

def north_classrooms(glazing):
    # At the western end of 01 a single column of narrow oblong windows
    # turns the corner into the round openings facing the north garden.
    randomizer=random.Random(1904)
    with group('01  教学楼西端与北庭窗列',ACA,*P(724.18,572.36)):
        with at(a=pi/2):
            # Lower floors back directly onto the link to the auditorium.
            # Only the upper pair of windows is exposed over the parapet.
            for k in (2,3):
                glazing(1.437,0,1.026+3.72*k,1.289,2.193,'plain',False,.878)
            with at(0,0,7.952):pipe(.254,.189,7.824)
        with at(a=pi):
            for k in range(4):round_light(-1.317,2.221+3.72*k,.386)
            # The stair bay in the centre has its own separate facade.
            for wing in range(2):
                start,stop=((2.71,30.708) if not wing else (57.821,84.939))
                spread=(stop-start)/8
                for j in range(8):
                    x=start+(j+.5)*spread
                    for k in range(4):
                        h=.962+k*3.72
                        glazing(-x,0,h,2.041,2.238,'plain',False,randomizer.uniform(.797,1.0))
                        if k==0:
                            for u in seql(-.938,.938,13):
                                box('铝',-x+u,.174,h+.044,.014,.017,2.177,.716)
                            box('窗框',-x,.177,h+1.05,2.102,.034,.022)
                    # Shallow individual parapets are visible in the aerial oblique.
                    box('瓷砖',-x,-.016,15.613,spread-.511,.265,.617,base=True)
                    box('檐口',-x,-.013,16.23,spread-.412,.303,.062,base=True)
                    if j in [1,5]:
                        pipe(-x-.5*spread,.181,15.771)
                        if wing==1 or j==5:
                            place('外墙 · 空调室外机',-x-.331,.006,4.053,0,.893)
                for j in (0,1):
                    x=(start+.158 if j==0 else stop-.17)
                    box('灰泥',-x,.055,.415,.19,.147,14.793)
            for x in (2.514,29.447,58.133,84.491):
                box('板岩',-x,.112,.419,.634,.103,.279)
                for j in range(4):box('铝',-x,.174,.445+j*.064,.588,.024,.013)
        for x in (6.13,19.781,31.84,61.33,78.614):
            ventilator(x,2.473 if x<45 else 6.347,15.574,.682)
        box('板岩',40.651,5.155,15.57,1.887,1.351,.317)
        box('风帽铝板',40.651,5.155,15.876,1.957,1.442,.081)

def west_library(glazing):
    # The staircase projects above the low wing, with a pair of windows
    # on each level. The dark membrane stops at the light-coloured annex.
    with group('04  图书馆西北角双窗与西翼屋面',ACA,*P(674.84,383.22)):
        with at(0,0,0,pi/2):
            for j in range(4):
                for i in (-1,1):
                    glazing(i*1.818,0,.903+3.824*j,1.731,2.003,'plain',False,.914 if j%2 else .848)
            pipe(-3.647,.172,18.356)
            for x in (-2.921,.017,2.961):
                box('外墙竖缝',x,.026,1.338,.031,.059,16.694)
            for z in (3.814,7.61,11.41,15.21):
                box('外墙竖缝',0,.026,z,7.675,.059,.019)
        with at((673.97-674.84)*S,(418.405-383.22)*S):
            w=13.948;d=26.004
            box('西翼暖灰屋面',0,0,7.799,w-.17,d-.17,.034,.98)
            for side in (-1,1):
                box('馆翼屋面收边',side*(w*.5-.082),0,7.8,.121,d,.367)
                box('馆翼屋面收边',0,side*(d*.5-.083),7.8,w,.122,.364)
                box('外挑托板',side*(w*.5-.052),0,8.151,.251,d+.073,.065)
                box('外挑托板',0,side*(d*.5-.05),8.153,w+.047,.247,.06)
            # Paired pipe run slightly east of the centre line, supported
            # above the rendered roof at nine intervals.
            for x in (.445,.606):
                tube('檐板暗边',(x,-12.917,8.043),(x,9.673,8.043),.058,N=9)
                tube('檐板暗边',(x,9.671,8.043),(x,9.671,7.808),.06,N=9)
                for y in seql(-12.411,9.224,9):
                    box('支架',x,y,7.821,.214,.122,.181)
            for y in (-8.044,-.388,7.343):
                box('馆翼屋面收边',.786,y,7.83,.439,.38,.172)
                box('铝',.786,y,8.002,.49,.427,.035)
            for j in range(-4,5):
                line('馆翼屋面收边',(-6.788,j*2.912),(6.78,j*2.912),.013,7.835,.93)

mat('实验楼灰色屋面','9f9b94','grey_plaster.jpg',3.78,.927,norm=.198)
def laboratory(glazing):
    """The two roof levels meet directly over the seventh bay from the west."""
    import porches
    rng=random.Random(50501)
    lo,split,hi=810.37,859.35,908.67
    front,north=409.64,376.62
    depth=(front-north)*S
    # The rear of the stair steps up before meeting the long southern elevation.
    with group(label(5),ACA):
        for j,(u1,u2,floors,h) in enumerate(((lo,split,4,15.432),(split,hi,5,19.217))):
            w=(u2-u1)*S;span=w/7
            with at(*P((u1+u2)*.5,(front+north)*.5)):
                foundation(0,0,w,depth,h,foot='楼脚拉毛')
                matroof='屋面沥青' if not j else '实验楼灰色屋面'
                rect(matroof,0,0,w-.231,depth-.235,h+.235,.901)
                for i in range(1,10):
                    box('檐板暗边',w*(i/10-.5),0,h+.237,.018,depth-.364,.009,.839)
                for i in range(1,6):
                    box('檐板暗边',0,depth*(i/6-.5),h+.238,w-.437,.016,.008,.795)
                # North wall, large casements above a dark stone water table.
                with at(0,-depth*.5,0,pi):
                    for i in range(7):
                        x=(i-3)*span
                        for k in range(floors):
                            if i==3 and k==0 and not j:
                                porches.stoop(x,0,3.24,3,1.22,.323,.144,'走廊水刷石')
                                porches.glazed_entry(x,.006,.469,2.825,2.899,4,True,'铝')
                                box('檐口',x,.882,3.446,3.564,1.815,.249,base=True)
                            else:
                                glazing(x,.003,1.061+k*3.77,2.072,2.194,'plain',
                                        i in (1,5) and k in (1,2),rng.uniform(.827,.983))
                            if k==0 and i!=3:
                                for t in seql(-.97,.97,12):
                                    box('铝',x+t,.184,1.094,.018,.024,2.094,.741)
                    for i in [1,4]:pipe((i-3.5)*span,.125,h+.253)
                    for k in range(floors):
                        box('灰泥',0,.067,3.546+k*3.768,w,.184,.16,base=True)
            # The east section has a visible blank return above the lower roof.
            if j:
                with at(*P(split,(front+north)*.5),pi/2):
                    box('灰泥',0,.016,15.824,depth-.07,.086,3.439,.903,grad=.711)
                    for m in (-7.501,7.458):
                        pipe(m,.196,h+.322,False)
                    for m in seql(-depth*.5,depth*.5,7):
                        box('外墙竖缝',m,.078,15.896,.027,.044,3.186)
        # Four-storey west return has a single bay exposed beyond the landings.
        for a,b,c,e,h in ((797.87,376.62,810.51,392.82,15.433),
                           (801.49,392.69,810.41,406.04,15.472)):
            with at(*P((a+c)/2,(b+e)/2)):
                foundation(0,0,(c-a)*S,(e-b)*S,h,foot='楼脚拉毛')
                rect('屋面沥青',0,0,(c-a)*S-.296,(e-b)*S-.304,h+.241,.843)
        with at(*P(805.98,406.04)):
            porches.stoop(0,.011,3.136,2,1.024,.324,.147,'走廊水刷石')
            porches.glazed_entry(0,.04,.331,2.728,2.784,4,True,'铝')
            box('檐口',0,.745,3.282,3.573,1.538,.216,base=True)
            box('阴缝',0,1.471,3.396,3.514,.135,.066)
            for j in range(1,4):glazing(0,.004,1.038+3.77*j,1.774,2.13,'plain')
            pipe(1.724,.154,15.723)
        with at(*P(801.49,401.98),pi/2):
            for i in range(4):glazing(.097,.008,1.038+3.77*i,1.609,2.131,'plain')
        with at(*P(810.37,407.87),pi/2):
            for i in range(4):glazing(0,.008,1.144+3.77*i,.838,1.613,'plain')
        with at(*P(803.92,376.62),pi):
            for x in (-1.289,1.287):
                for i in range(4):glazing(x,.007,1.013+3.77*i,1.608,2.206,'plain')
    with group('05  实验楼南墙 · 浅拱窗与通风竖井',ACA,*P(lo,front)):
        xs=seql(0,(split-lo)*S,8)+seql((split-lo)*S,(hi-lo)*S,8)[1:]
        ducts=(1,2,4,5,9)
        for i,x in enumerate(xs):
            tall=i>=7
            floors=5 if tall else 4
            top=19.736 if tall else 15.959
            if i in ducts:
                # Vertical exhaust ducts have an external wrap, steel collars
                # and an elbow that projects back over the roof.
                box('瓷砖',x,.203,.361,.53,.521,top-.377,grad=.839)
                box('风帽铝板',x,.491,.744,.294,.262,top-.789,.885)
                for k in range(9+(2 if tall else 0)):
                    box('铝',x,.481,.839+1.647*k,.367,.342,.052,.829)
                for t in (-1,1):
                    box('檐口',x+t*.257,.241,top-.174,.101,.717,.244,base=True)
            elif i in (0,7,14):
                box('瓷砖',x,.128,.321,.497,.389,top-.274,grad=.826)
                box('檐口',x,.167,top,.614,.469,.078)
            else:
                box('瓷砖',x,.099,.411,.261,.332,top-.409,grad=.796)
                box('檐口',x,.129,top,.349,.377,.061,base=True)
            if i==14:break
            m=(x+xs[i+1])*.5
            for k in range(floors):
                glazing(m,.009,1.036+3.77*k,1.933,2.071,'plain',False,rng.uniform(.816,.973))
                if k==0:
                    for u in seql(-.882,.882,13):
                        box('铝',m+u,.188,1.067,.014,.02,2.013,.684)
                    box('窗框',m,.188,2.076,1.864,.051,.022)
                if (i,k) in ((0,2),(1,3),(3,3),(4,2),(6,1),(7,1),(8,3),(10,2),(11,4),(12,3)):
                    place('外墙 · 空调室外机',m+.171,.023,.236+3.77*k,0,.876)
            shallow_hood(m,.016,top-1.327,2.228,.438)
            if i in (0,6,11):pipe(m-1.214,.121,top-.163,False)
        # The rectangular frame has six distinct openings over the lower roof.
        a=1.348;b=xs[7]-.411
        for x in seql(a,b,7):
            for y in (-7.717,-10.345):
                box('瓷砖',x,y,15.668,.193,.236,2.817)
                box('板岩',x,y,15.674,.398,.402,.212)
            box('檐口',x,-9.026,18.345,.222,2.884,.176,base=True)
        for y in (-7.717,-10.345):
            box('瓷砖',(a+b)*.5,y,18.447,b-a+.301,.237,.286,base=True)
        for i in ducts:
            x=xs[i]
            h=(15.675 if i<7 else 19.458)
            with at(x,0,h):
                box('风帽铝板',0,-1.302,.151,.337,3.725,.311)
                box('风帽铝板',0,-2.784,.15,.831,.367,.325)
                box('铝',0,.407,-.329,.319,.371,.764)
                for u in (-2.369,-1.071,-.423):
                    box('支架',0,u,.01,.484,.126,.167)
                    box('铝',0,u,.157,.371,.082,.337)
                ventilator(.026,-3.216,.032,.866 if i!=4 else .84)
        for x in (xs[10]+.52,xs[13]-.083):
            ventilator(x,-12.623,19.472,.624)
        for x in (xs[4],xs[11]):
            box('板岩',x,-6.231,15.696 if x<xs[7] else 19.467,.711,1.124,.164)
            box('风帽铝板',x,-6.231,15.86 if x<xs[7] else 19.631,.779,1.168,.066)

def shallow_hood(cx,cy,z,span=2.22,rise=.436):
    # A narrow segmental arch over each top opening. Use the same white
    # tile as the wall and a separate projecting rim to catch light.
    with at(cx,cy,z):
        for j in range(16):
            a=-1.+j*.125;b=a+.125
            p=(span*.5*a,.13,rise*(1.-a*a))
            q=(span*.5*b,.13,rise*(1.-b*b))
            face('瓷砖',[(p[0],.04,0),(q[0],.04,0),(q[0],.04,q[2]+.032),(p[0],.04,p[2]+.032)],t=.901)
            tube('檐口',p,q,.079,.079,N=7)
        for s in (-1,1):
            box('檐口',s*(span*.5-.04),.099,-.12,.161,.191,.18,base=True)

def south_classrooms(glazing):
    # The west end carries a stack of four round panes behind the stone
    # columns. On the two long wings use narrow paired sash windows.
    rnd=random.Random(110251)
    with group('01  南院窗列与圆窗',ACA,*P(724.18,590.91)):
        for j in range(4):
            round_light(1.616,2.115+j*3.72,.408)
        for start,stop in ((3.129,30.679),(57.829,84.963)):
            span=(stop-start)/8.
            for i in range(9):
                x=start+span*i
                w=.292 if i%4 else .514
                box('瓷砖',x,.099,.429,w,.263,15.151,grad=.748)
                box('檐口',x,.113,15.578,w+.085,.295,.485,base=True)
                if i in (0,3,7):pipe(x,.325,15.817,False)
                if i==8:break
                u=x+.5*span
                for m in range(4):
                    z=1.006+3.72*m
                    glazing(u,.006,z,2.069,2.172,'plain',False,rnd.uniform(.784,.964))
                    if m==0:
                        for t in seql(-.962,.962,14):box('铝',u+t,.188,1.014,.014,.018,2.125,.653)
                        box('铝',u,.193,2.117,2.11,.021,.021,.881)
                    if (i,m) in ((4,1),(6,3),(3,2)):
                        place('外墙 · 空调室外机',u+.318,.021,z-.783,0,.852)
                box('瓷砖',u,.011,15.687,span-.445,.241,.331)
                box('檐口',u,.031,16.012,span-.383,.29,.058)
                shallow_hood(u,.033,14.626)
            for u in (start+2.1,stop-3.072):
                box('板岩',u,.075,.373,.569,.088,.25)
                for j in range(4):box('铝',u,.137,.397+.061*j,.538,.022,.011,.898)

def south_entry(glazing):
    import porches
    # Coordinates follow the projecting central stair bay, at its south face.
    with at(0,6.49):
        for s in (-1,1):
            for x in (7.216,11.15):
                for i in range(4):
                    glazing(s*x,0,.983+3.749*i,2.138,2.192)
                shallow_hood(s*x,.015,14.746,2.352,.451)
                for u in seql(-.961,.961,14):
                    box('铝',s*x+u,.167,.997,.014,.018,2.162,.68)
            pipe(s*13.082,.187,16.09)
            for x in (5.174,9.138):
                box('瓷砖',s*x,.073,.424,.229,.24,15.487,grad=.778)
            place('外墙 · 空调室外机',7.216*s,.022,4.001,0,.903)
    # The middle three windows and the south porch sit on the projecting stair bay.
    with at(0,7.154):
        for j in (-1,0,1):
            x=j*2.891
            for i in range(1,4):
                glazing(x,.012,1.036+3.722*i,1.901,2.334,'stair')
            shallow_hood(x,.027,14.718,2.166,.684)
        for i in (-1,1):
            box('灰泥',4.111*i,.137,.43,.368,.379,15.385,grad=.8)
            for z in (4.649,15.79):box('檐口',4.1*i,.165,z,.469,.452,.123,base=True)
        porches.stoop(0,.003,7.03,steps=3,depth=2.652,tread=.347,rise=.144,k='走廊水刷石')
        porches.glazed_entry(0,.031,.466,5.562,2.96,6,True,'铝')
        box('檐口',0,1.31,3.632,7.135,2.771,.315,base=True)
        box('灰泥',0,2.46,3.922,7.068,.444,.867,base=True)
        box('阴缝',0,2.706,3.703,7.124,.028,.046)
        box('檐口',0,2.492,4.793,7.14,.557,.067,base=True)
        sign('教学楼 A 区',3.854,.551,0,2.697,4.066,'dark')
        for s in (-1,1):
            x=3.138*s
            box('瓷砖',x,2.268,.43,.369,.363,3.231,grad=.826)
            box('基石',x,2.268,.464,.435,.452,.289)
            box('檐口',x,2.268,3.493,.473,.471,.151,base=True)
            solid(x,2.268,.429,.452)
            box('入口地排',s*1.896,1.477,3.567,.626,.361,.084,base=True)
        for i in (-2,-1,0,1,2):
            x=i*1.19
            box('入口地排',x,3.671,.041,1.159,.21,.036)
            for j in range(16):box('铝',x+(j-7.5)*.071,3.671,.078,.018,.188,.008,.681)
