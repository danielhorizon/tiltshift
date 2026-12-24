"""Harvard Memorial Hall, from Annenberg Hall to Sanders Theatre."""
from math import cos, pi, sin
from art import ashlar, brass, brick, glass, metal, rectangle, shingle, warm

PLACE = dict(name="Harvard Memorial Hall", at=[-71.1151111363, 42.3759730257],
             angle=-9.25, group="attraction", view=[3, -2, 21, 18.17, 56, -19],
             detail=121, replace=[[0, 0, 3, 3]])

RED = brick("9a523d")
RUSSET = brick("7d463b")
STONE = ashlar("b28366")
BUFF = ashlar("d3b392")
BASE = ashlar("967768")
SLATE = shingle("596166")
PALE = shingle("9c9c96")
CLAY = shingle("a56756")
LEAD = metal("504d46")
IRON = metal("413f39")
COPPER = metal("637b75")
PANE = glass("38414b")
BRONZE = brass("ad9061")
FIRE = warm("ad7956")


def offsets(n, span):
    return [(i+.5)*span/n-span/2 for i in range(n)]


def point(m, f, x, z, w, h, paint, out):
    """Two sloping sides of a lancet above a straight stem."""
    sill = z+h-min(.7*w, .35*h)
    f.panel(x, z, w, sill-z, paint, out)
    m.tri(f.pt(x-w/2, sill, out), f.pt(x+w/2, sill, out), f.pt(x, z+h, out), paint)


def lancet(m, f, x, z, w, h, lit=False, out=.09, split=False):
    if m.detail:
        point(m, f, x, z-.17, w+.39, h+.55, BUFF, out-.04)
        f.panel(x, z-.31, w+.68, .18, STONE, out+.05)
    point(m, f, x, z, w, h, FIRE if lit else PANE, out)
    if split and m.detail:
        for a in (-.24, 0, .24):
            f.panel(x+w*a, z, .108, h-w*abs(a)*1.49, STONE, out+.1)
        for r in (.33, .65):
            f.panel(x, z+r*h, w, .11, LEAD, out+.09)


def stripes(m, base, top, lo, hi, chevrons=False):
    """Strips of slate with a band of contrasting sawteeth."""
    def between(t):
        return [(x+(u-x)*t, y+(v-y)*t) for (x,y),(u,v) in zip(base,top)]
    stop = [(0, SLATE), (.13, CLAY), (.21, SLATE), (.49, PALE),
            (.6, CLAY), (.665, SLATE), (.87, CLAY), (.94, SLATE), (1, None)]
    if not m.detail:
        stop = [(0, SLATE), (.49, CLAY), (.64, SLATE), (1, None)]
    for (t, mat), (u, _) in zip(stop, stop[1:]):
        a, b = between(t), between(u)
        z, h = lo+t*(hi-lo), lo+u*(hi-lo)
        if chevrons and m.detail and t == .6:
            for v, w in zip(m.walls(a), m.walls(b)):
                n = max(3, round(v.length/2.88))
                for i in range(n):
                    p, q = v.pt(i*v.length/n,z), v.pt((i+1)*v.length/n,z)
                    r, s = w.pt(i*w.length/n,h), w.pt((i+1)*w.length/n,h)
                    c = w.pt((i+.5)*w.length/n, h)
                    m.tri(p,q,c,CLAY)
                    m.tri(p,c,r,mat)
                    m.tri(q,s,c,mat)
        else:
            m.sides(a, z, b, h, mat)
    m.cap(top, hi, LEAD)


def spike(m, x, y, z, height, stone=False):
    r = .56 if stone else .16
    m.column(x, y, z, r, height*.67, BUFF if stone else IRON, 6, .085)
    if m.detail:
        m.column(x, y, z+height*.62, .18, .19, BRONZE, 6)
        m.beam((x-.41,y,z+height*.8),(x+.41,y,z+height*.8),.061,IRON,4)
    m.column(x, y, z+height*.655, .08, height*.345, IRON, 4, .036)


def hall(m):
    x, y = -19.75, -4.4
    m.box(x,y,-2.36,50.65,20.07,4.05,BASE,bottom=False)
    m.box(x,y,1.66,50.18,19.84,12.85,RED,top=False,bottom=False)
    for j, f in enumerate(m.walls(rectangle(x, y, 50.18, 19.84))):
        if j == 1:
            continue
        if m.detail:
            for z in (1.68, 4.53, 12.89, 13.49):
                f.panel(f.length/2, z, f.length, .26, BUFF, .063)
        if j == 3:
            m.tri(f.pt(0,14.51,.46), f.pt(f.length,14.51,.46), f.pt(f.length/2,27.48,.46), RED)
            for k in range(5):
                h = 9.35-abs(k-2)*1.29
                lancet(m, f, f.length/2+(k-2)*2.58, 6.31, 1.88, h, k==2, split=True)
            continue
        step = (f.length-2.2)/9
        for k in range(9):
            s = 1.1+step*(k+.5)
            lancet(m, f, s, 5.4, 3.11, 7.24, (k*3+2*j)%7<2, split=True)
            if m.detail:
                for dx in (-.67,.67):
                    f.panel(s+dx, 2.51, .9, 1.49, PANE, .14)
                f.box(s+step/2, .07, .56, .69, 12.67, RUSSET, .29, BUFF)
                f.box(s+step/2, 3.73, .75, .83, .24, BUFF, .37)
        f.box(f.length/2,13.92,f.length,.75,.55,STONE,.15)
    stripes(m, rectangle(x,y,50.94,20.98),rectangle(x,y,50.94,.56),14.37,26.84,True)
    m.box(x,y,26.82,50.88,.65,.37,COPPER,bottom=False)
    if m.detail:
        for i in range(38):
            m.box(-44.4+i*1.31, y,27.17,.38,.42,.36,BUFF,bottom=False)
    for sign in (-1,1):
        # Flanking piers at the high west gable.
        u,v = -42.04, y+sign*11.68
        m.box(u, v, -2.12, 5.64, 4.72, 12.1, RED, top=STONE,bottom=False)
        stripes(m,rectangle(u,v,5.84,4.95),rectangle(u,v,1.55,1.39),9.96,14.2)
        if m.detail:
            for side in m.walls(rectangle(u,v,5.64,4.72)):
                for s in (-.82,.82):
                    lancet(m,side,side.length/2+s,3.46,.87,4.97)
    m.box(-44.62,y,13.85,.69,20,.55,STONE,bottom=False)
    for v in (-14.73,5.93):
        m.beam((-44.99,v,14.29),(-44.99,y,27.67),.31,BUFF,5)
    spike(m,-44.99,y,27.48,2.02)


def theatre(m):
    # Faceted fan of the theatre, with a flatter pale crown set inside it.
    def fan(r):
        return [(19.72,-4.55-r)]+[(31.4+r*cos(i*pi/12), -4.55+r*sin(i*pi/12))
                                  for i in range(-6,7)]+[(19.72,-4.55+r)]
    base = fan(17.14)
    m.prism(base, -2.51, 2.33, BASE, cap=False)
    m.prism(base, 2.33, 13.47, RED, cap=False)
    for j, f in enumerate(m.walls(base)[:-1]):
        s=f.length/2
        for k, dx in enumerate(offsets(3 if j in (0,13) else 1,f.length)):
            lancet(m,f,s+dx,4.93,2.28,6.68,(7*j+3*k)%13<3,split=True)
            if m.detail:
                f.panel(s+dx,2.91,1.45,1.35,PANE,.12)
        if m.detail:
            f.box(.12,.5,.55,.63,12.29,RUSSET,.24,BUFF)
            for z in (2.31,4.36,11.81):
                f.panel(s,z,f.length,.26,BUFF,.075)
    m.prism(fan(17.49),13.42,14.04,STONE)
    stripes(m,fan(17.73),fan(8.82),14.06,25.82,True)
    m.prism(fan(8.91),25.79,26.5,LEAD,cap=PALE)
    m.prism(fan(8.36),26.48,26.92,PALE,cap="d0cfbf")
    if m.detail:
        for i in range(-5,6,2):
            a=i*pi/12
            u,v=31.4+14.92*cos(a),-4.55+14.92*sin(a)
            m.box(u,v,15.91,3.64,3.83,3.64,RUSSET,a,top=SLATE,bottom=False)
            f=m.walls(rectangle(u,v,3.64,3.83,a))[1]
            lancet(m,f,f.length/2,16.68,1.34,2.16)
            m.prism(rectangle(u,v,3.83,4,a),19.54,22.57,SLATE,roof=rectangle(u,v,1.21,.38,a))
        for v in (-9.56,-4.55,.46):
            m.box(30.55,v,26.91,13.87,.14,.14,"b4ada3",bottom=False)


def roundel(m,f,s,z,r):
    # Plain radial stonework around tinted glass, no pictorial windows.
    def disk(a, rad, out):
        return f.pt(s+cos(a)*rad, z+sin(a)*rad, out)
    for i in range(24):
        a,b=i*pi/12,(i+1)*pi/12
        m.tri(f.pt(s,z,.296),disk(a,r,.296),disk(b,r,.296),
              FIRE if i%6 in (3,4) else PANE)
        m.quad(disk(a,r,.296),disk(a,r+.34,.296),disk(b,r+.34,.296),disk(b,r,.296),BUFF)
        if m.detail and i%3 == 0:
            m.beam(f.pt(s,z,.43),disk(a,r,.43),.091,STONE,4)
    if m.detail:
        for i in range(8):
            a=(i+.5)*pi/4
            x,y=r*.684*cos(a),r*.684*sin(a)
            for k in range(6):
                def petal(t):
                    return f.pt(s+x+.73*cos(t),z+y+.73*sin(t),.47)
                m.beam(petal(k*pi/3),petal((k+1)*pi/3),.068,BUFF,4)
            m.tri(f.pt(s,z,.51),disk(i*pi/4,.49,.51),disk((i+1)*pi/4,.49,.51),BUFF)


def transept(m):
    mid=11.32
    m.box(mid,-4.71,-2.18,17.56,26.6,22.23,RED,bottom=False,top=False)
    # The ridge runs north to south, behind the twin pointed stair towers.
    stripes(m,rectangle(mid,-4.71,17.88,26.67),rectangle(mid,-4.71,.76,26.67),19.97,30.77)
    for j,f in enumerate(m.walls(rectangle(mid,-4.71,17.56,34.26))):
        if j in (1,3):
            continue
        s=f.length/2
        x,y=f.xy(s,-1.98)
        m.box(x,y,-2.18,9,4.02,22.53,RED,bottom=False)
        g=rectangle(x,y,9.56,4.32)
        m.prism(g,20.26,26.97,SLATE,roof=rectangle(x,y,.36,4.32))
        m.tri(f.pt(s-4.84,20.24,.29),f.pt(s+4.84,20.24,.29),f.pt(s,27.4,.29),RED)
        for t in (-1,1):
            m.beam(f.pt(s,27.4,.38),f.pt(s+t*4.84,20.26,.38),.22,BUFF,5)
        point(m,f,s,.12,8.41,14.16,BUFF,.12)
        point(m,f,s,.12,7.75,13.64,RUSSET,.18)
        for k in (-1,1):
            x=s+k*1.71
            lancet(m,f,x,.22,3.04,5.27,False,.32)
            if m.detail:
                f.panel(x,.27,2.67,3.28,LEAD,.43)
                f.panel(x,.27,.12,3.28,BRONZE,.5)
        roundel(m,f,s,9.37,2.78)
        point(m,f,s,14.75,8.6,6.06,STONE,.39)
        point(m,f,s,14.91,7.83,5.42,RED,.48)
        lancet(m,f,s,15.23,1.41,3.01,False,.59)
        lancet(m,f,s,21.52,1.66,3.64,False,.45,True)
        for z in (5.66,14.15,20.33):
            f.panel(s,z,9.08,.38,BUFF,.41)
        for t in (-1,1):
            x,y=f.xy(s+t*6.73,-1.37)
            m.box(x,y,-2.12,4.41,4.76,18.61,RUSSET,top=False,bottom=False)
            for w in m.walls(rectangle(x,y,4.41,4.76)):
                p=w.length/2
                if m.detail:
                    for z in (1.38,6.51,11.39,15.53):
                        w.panel(p,z,w.length,.29,BUFF,.073)
                    for dx in offsets(3,3.36):
                        lancet(m,w,p+dx,7.23,.67,3.51)
                        lancet(m,w,p+dx,12.46,.67,2.08)
                w.box(p,16.24,w.length,.36,.39,STONE,.1)
            stripes(m,rectangle(x,y,4.83,5.07),rectangle(x,y,.31,.51),16.61,28.29)
            if m.detail:
                g=m.walls(rectangle(x,y,3.6,3.9))[j]
                g.box(g.length/2,16.68,1.41,.78,2.58,RED,-.22,LEAD)
                lancet(m,g,g.length/2,16.69,.78,2.36,False,.24)
            spike(m,x,y,28.18,2.68)
        for k in range(4):
            f.box(s,-.39+k*.15,9.75-k*.14,.66,.6,BASE,2.27-k*.62,STONE)
        m.light(*f.xy(s,2.38),4.71,10.72,"ffd293")
        m.light(*f.xy(s,3.32),14.64,10.44,"ffc079")


def tower(m):
    x,y=18.52,-4.71
    def ring(w,d):
        return rectangle(x,y,w,d)
    m.box(x,y,17.8,12.51,14.31,26.51,RED,top=False,bottom=False)
    for j,f in enumerate(m.walls(ring(12.51,14.31))):
        s=f.length/2
        for t in (-1,1):
            lancet(m,f,s+t*2.31,33.53,1.02,2.45,j==1 and t==1)
        for i,dx in enumerate(offsets(6,f.length-1.63)):
            lancet(m,f,s+dx,38.43,1.43,3.82,(i+2*j)%5==2)
        if m.detail:
            for z in (32.84,37.4,42.23,43.29):
                f.panel(s,z,f.length,.29,BUFF,.13)
            for dx in offsets(16,f.length-1):
                f.panel(s+dx,43.7,.25,.41,LEAD,.17)
    for z,height,lip,mat in [(37.8,.43,.21,STONE),(42.53,.36,.18,BUFF),
                               (44.05,.75,.48,STONE),(44.8,.38,.55,COPPER)]:
        m.box(x,y,z,12.51+2*lip,14.31+2*lip,height,mat,bottom=False)
    stripes(m,ring(12.56,14.58),ring(7.83,8.94),45.11,59.73,True)
    for j,f in enumerate(m.walls(ring(12.56,14.58))):
        s=f.length/2
        if m.detail:
            f.box(s,46.08,1.58,2.46,5.97,RUSSET,-1.18)
            lancet(m,f,s,47.32,.96,3.74,False,.17)
            bx,by=f.xy(s,-1.18)
            m.prism(rectangle(bx,by,1.81,2.66,f.angle),52.04,55.98,COPPER,
                    roof=rectangle(bx,by,.27,.47,f.angle))
            spike(m,bx,by,55.85,1.26)
        m.light(*f.xy(s,2.81),40.84,10.81,"ffbf7f")
    for u,v in ring(11.96,13.88):
        m.column(u,v,36.99,.71,8.45,RUSSET,8)
        for z in (37.83,42.48,44.26):
            m.column(u,v,z,.81,.34,BUFF,8)
        spike(m,u,v,45.38,8.55,True)
    m.box(x,y,59.65,8.18,9.36,.58,LEAD,bottom=False)
    for f in m.walls(ring(7.54,8.91)):
        s=f.length/2
        f.box(s,61.29,f.length,.16,.17,IRON)
        if m.detail:
            for dx in offsets(11,f.length):
                f.box(s+dx,60.17,.12,.13,1.5,IRON)
    for u,v in ring(7.54,8.91):
        spike(m,u,v,60.11,4.31)


def service(m):
    # A pair of low flat roof levels steps back towards Everett Street.
    rear=[(-33.91,4.97),(.75,4.97),(.75,15.54),(-12.48,15.54),
          (-12.48,24.23),(-8.87,24.23),(-15.02,34.12),(-25.75,28.86),(-33.91,22.13)]
    m.prism(rear,-2.43,6.31,RUSSET,cap="6e7170")
    m.box(-16.72,10.62,5.84,33.8,10.43,2.24,STONE,top="75797a",bottom=False)
    if m.detail:
        for f in m.walls(rear):
            f.box(f.length/2,6.28,f.length,.23,.32,STONE)
        for i in range(6):
            m.box(-30+i*5.12,11.89,8.02,3.51,3.32,.62,LEAD,top="a29d91",bottom=False)
        for x,y in [(-23,21),(-18,21),(-18,26)]:
            m.box(x,y,6.29,3.48,3.94,1.04,LEAD,top="b0b3ac",bottom=False)


def build(m):
    hall(m)
    theatre(m)
    transept(m)
    tower(m)
    service(m)
