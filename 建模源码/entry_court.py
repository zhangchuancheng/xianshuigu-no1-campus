"""东门两侧的传达室、门廊、方砖广场。保持中间通道可通行。"""
from finishes import *
import porches

AXIS=581.53
STONE=1016.93
HOUSES=[(1013.46,547.223),(1013.46,615.837)]
mat('门廊灰线','77766e','chalk.jpg',1.719,.726)
mat('传达室粉墙','f0eee9','chalk.jpg',3.652,.79,norm=.145)
mat('门廊钢桁架','57605e','grey_plaster.jpg',1.935,.406,.472)
mat('雨棚茶玻璃','647876',rough=.245,metal=.376,kind='glass')
mat('门廊石基','766d6b','granite.jpg',1.04,.779,norm=.14)
mat('门廊口花砖','ce8c78','pavers.jpg',2.73,.867,norm=.233)
mat('门廊方砖','d8d3c9','pavement.jpg',5.636,.897,norm=.23)

def steel_hood(side):
    # Curved metal lattice visible through the outer white frames in photos 01 and 03.
    # The grid continues over the station; the large square opening beside it stays empty.
    with at(-side*.392,.543,3.864):
        span=8.824
        def pt(x,a,r=1.316):
            return (x,.206+r*cos(a),r*sin(a))
        for j,x in enumerate(seql(-span/2,span/2,9)):
            for r in (1.096,1.324):
                chain('门廊钢桁架',[pt(x,t,r) for t in seql(.016,pi-.016,23)],.027,7)
            for i in range(16):
                t=i*pi/16
                tube('铝',pt(x,t,1.096),pt(x,t+pi/16,1.324),.014,N=6)
                if i%2==0:tube('门廊钢桁架',pt(x,t,1.096),pt(x,t,1.324),.014,N=6)
        for i in range(15):
            a=pi*i/14
            tube('门廊钢桁架',pt(-span*.51,a),pt(span*.51,a),.022,N=6)
            if i<14:
                face('雨棚茶玻璃',[pt(-span/2,a,1.15),pt(span/2,a,1.15),pt(span/2,a+pi/14,1.15),
                              pt(-span/2,a+pi/14,1.15)],t=.728 if i<4 else .884)
        for t in (0,pi):
            for z in (-.158,-.061,.021):
                box('门廊钢桁架',0,pt(0,t)[1],z,span+.247,.137,.061,base=True)

def corner(x,y,h):
    box('传达室粉墙',x,y,.009,.811,.773,h,grad=.89)
    solid(x,y,.824,.786)
    box('门廊石基',x,y,.001,.857,.819,.907)
    for z in (.906,1.151,1.443,1.787):
        box('门廊灰线',x,y,z,.829,.787,.075,.696)
    for side in (-1,1):
        box('门廊灰线',x+side*.406,y+.044,2.216,.009,.016,h-2.251)

def houses(glazing):
    for i,(u,v) in enumerate(HOUSES):
        side=i*2-1
        with group(label(30)+(' · 北' if i==0 else ' · 南'),GATE,*P(u,v),-pi/2):
            # The glazed room is set back from the narrow high portal.
            # The latter is 12.0 x 3.7 m, independent of the building behind.
            h=3.391;w=8.323;d=5.284
            with at(-side*.94,-1.817):
                foundation(0,0,w,d,h,foot='门廊石基')
                for k in range(4):
                    with at(a=k*pi/2):
                        length,depth=(w,d) if k%2==0 else (d,w)
                        with at(0,depth/2):
                            if (i==1 and k==3) or (i==0 and k==1):
                                porches.glazed_entry(-.781,.027,.156,2.33,2.72,2,False,'铝')
                                porches.stoop(-.781,.041,2.614,1,.743,.313,.128,'楼脚拉毛')
                                glazing(1.435,.004,.931,1.543,1.826,'eu_plain')
                            elif k%2:
                                for sign in (-1,1):glazing(sign*1.219,.019,.989,1.93,1.786,'plain')
                            else:
                                # Narrow piers break up the windows of the street side.
                                gap=(length-.47)/5
                                for j in range(5):
                                    x=(j-2)*gap
                                    glazing(x,.009,.861,1.227,1.944,'eu_plain' if not k else 'plain')
                                    if not k:
                                        for r in (-1,1):
                                            box('传达室粉墙',x+r*(gap/2-.057),.079,.048,.144,.223,3.244)
                                            for z in (1.149,1.421,1.792):
                                                box('门廊灰线',x+r*(gap/2-.057),.092,z,.154,.224,.042)
                                            box('门廊石基',x+r*(gap/2-.057),.086,.008,.161,.264,.741)
                box('檐口',0,.009,3.179,w+.49,d+.451,.185,base=True)
                box('阴缝',0,0,3.361,w+.412,d+.447,.095)
                box('檐板暗边',0,.035,3.683,w-.357,d-.417,.034)
            steel_hood(side)
            # Freestanding outer frames are interrupted by an open rectangular light well.
            z=5.993
            for s in (-1,1):
                x=s*5.618
                for t in (-1,1):
                    corner(x,t*1.437,z)
                box('传达室粉墙',x,0,z,.815,3.656,1.154,base=True)
                box('铝',x,0,z+1.152,.854,3.715,.043)
                for j in range(3):
                    box('阴缝',x+s*.408,.103,4.77+.247*j,.016,.029,.171)
            for t in (-1,1):
                box('传达室粉墙',0,t*1.437,z,10.422,.782,1.154,base=True)
                box('铝',0,t*1.437,z+1.152,10.46,.804,.043)
                for j in range(6):
                    box('门廊灰线',(j-2.5)*1.762,t*1.829,z+.029,.009,.005,1.104,.69)
            # Five narrow cross members between the two end portals.
            for j in range(1,6):
                x=(j-3)*1.844
                box('传达室粉墙',x,0,6.714,.159,2.182,.371,base=True)
                box('檐口',x,0,7.083,.182,2.246,.049)
            # Faces are interrupted by one metal security grille.
            for s in (-1,1):
                with at(-side*4.664,-3.018+1.213*s):
                    for a in seql(-.49,.49,7):box('铝',0,a,.994,.041,.017,1.751,.794)
            # Drip edge over the pedestrian door.
            box('檐口',side*3.865,-2.618,3.117,1.446,3.126,.187,base=True)

def plaza():
    # The front plaza is mostly open. The spring planting is in four
    # continuous beds beside the white buildings, clear of both arches.
    flat('门廊方砖',919.45,392,1018.6,535.04,.0214,.981)
    flat('门廊方砖',919.45,535.04,1017.58,625.63,.022,.979)
    flat('门廊方砖',919.45,625.63,996.27,689.66,.0187,.981)
    flat('门廊方砖',919.45,689.66,973.61,762.42,.0195,.978)
    flat('门廊方砖',956.12,689.68,981.92,726.27,.0201,.977)
    for y in (491.365,672.145):
        flat('混凝土',914.67,y-12.016,968.41,y+12.016,.0295,.97)
        # Short red apron under the arch, flared into the openings in the planted strip.
        for j in range(2):
            a,b=((916.061,9.286),(927.147,13.23),(937.79,10.127))[j:j+2]
            p=[P(x,y+dy,.036) for x,dy in [(a[0],a[1]),(b[0],b[1]),(b[0],-b[1]),(a[0],-a[1])]]
            face('门廊口花砖',p,[(x/4.52,z/4.52) for x,z,_ in p],t=.849 if y>560 else 1)
        for d in (-9.48,9.48):
            line('檐口',P(920,y+d),P(938,y+d),.07,.038)
    flat('门廊口花砖',926.52,564.06,939.86,598.94,.031,.976)
    for x in (936.26,936.89,937.52,938.15):
        flat('基石',x,564.82,x+.524,598.18,.034,.942)
    for x in seql(948.1,1006.8,8):
        line('外墙竖缝',P(x,393.45),P(x,624.89),.031,.029,.941)
    for y in seql(408.4,685.5,19):
        line('外墙竖缝',P(947.71,y),P(1015.6 if y<626 else 994.51,y),.027,.028,.961)
    for s in (-1,1):
        for dx in range(8):
            x=1002+dx*1.502
            y=AXIS+s*18.14
            flat('基石',x,y-1,x+1.5,y+1,.044,.985)
