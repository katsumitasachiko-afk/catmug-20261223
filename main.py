"""Coffee Pawprint Alibi — scan-converted cubic paths on a supersampled canvas."""
import math
import os
import struct
import zlib

W = 1024
S = 3
N = W*S
pixels = bytearray(N*N*3)
ink, orange, stripe, cream = '43242a', 'ff9b30', 'ca501c', 'fff0cc'


def fill(points, color):
    rows = {}
    for (a,b),(c,d) in zip(points,points[1:]+points[:1]):
        if b>d:
            a,b,c,d=c,d,a,b
        for y in range(max(0,math.ceil(b*S-.5)),min(N,math.ceil(d*S-.5))):
            x=a*S+(y+.5-b*S)*(c-a)/(d-b)
            rows.setdefault(y,[]).append(max(0,min(N,math.ceil(x-.5))))
    rgb=bytes.fromhex(color)
    for y,xs in rows.items():
        xs.sort()
        for a,b in zip(xs[::2],xs[1::2]):
            pixels[(y*N+a)*3:(y*N+b)*3]=rgb*(b-a)


def oval(color,x,y,w,h,angle=0):
    c,s=math.cos(angle),math.sin(angle)
    ring=[]
    for i in range(128):
        a=i*math.pi/64
        u,v=w*math.cos(a),h*math.sin(a)
        ring.append((x+c*u-s*v,y+s*u+c*v))
    fill(ring,color)


def path(start,*segments):
    pts=[start]
    for seg in segments:
        if len(seg)==2:
            pts.append(seg)
            continue
        x,y=pts[-1]
        a,b,c,d,e,f=seg
        for i in range(1,49):
            t=i/48
            u=1-t
            pts.append((u**3*x+3*u*u*t*a+3*u*t*t*c+t**3*e,
                        u**3*y+3*u*u*t*b+3*u*t*t*d+t**3*f))
    return pts


def paint(color,*parts):
    fill(path(*parts),color)


def stroke(color,width,*parts):
    pts=path(*parts)
    r=width/2
    left,right=[],[]
    for i,(x,y) in enumerate(pts):
        a,b=pts[max(0,i-1)]
        c,d=pts[min(len(pts)-1,i+1)]
        k=r/math.hypot(c-a,d-b)
        left.append((x+k*(d-b),y-k*(c-a)))
        right.append((x-k*(d-b),y+k*(c-a)))
    fill(left+right[::-1],color)
    for x,y in (pts[0],pts[-1]):
        oval(color,x,y,r,r)


def kitchen():
    paint('ffe7b5',(0,0),(1024,0),(1024,610),(0,610))
    for x in range(0,1025,174):
        stroke('f8d59e',6,(x,0),(x,610))
    for y in (95,269,443):
        stroke('f8d59e',6,(0,y),(1024,y))
    # A quiet shelf of kitchen canisters.
    for x,y,col in [(755,135,'a2c6aa'),(899,94,'edaf72')]:
        stroke(col,115,(x,y+40),(x,224))
        stroke('fff1d2',13,(x-33,y+39),(x-33,y+74))
        stroke('bd7952',22,(x-51,y),(x+51,y))
        oval('bd7952',x,y-13,17,12)
    stroke('edbe86',38,(680,296),(1030,296))
    stroke('c28255',27,(675,278),(1030,278))
    stroke('ffeec4',7,(676,265),(1030,265))
    paint('ffc581',(0,580),(1024,580),(1024,1024),(0,1024))
    stroke('ce8054',16,(0,580),(1024,580))
    stroke('ffe4ac',8,(0,592),(1024,592))
    for x,y,w in [(0,678,115),(865,883,175),(22,947,159),(61,950,45),(360,985,155),(920,854,90)]:
        oval('e69960',x,y,w,3)
    for i in range(41):
        color=bytes((255-i,197-i,129-i)).hex()
        oval(color,326,814,322-i,96-i)
        oval(color,781,756,255-i,83-i)


def spill():
    paint('482124',(655,714),(754,722,930,759,903,810),
          (887,844,772,833,798,870),(842,935,679,984,516,960),
          (375,940,389,888,472,858),(536,835,469,800,550,781),
          (602,769,628,758,655,714))
    paint('aa5733',(583,797),(684,768,824,810,765,836),
          (705,863,821,892,711,927),(583,969,386,907,500,871),
          (547,856,493,826,583,797))
    stroke('e99959',9,(482,902),(510,938,646,945,701,922))
    oval('ffda94',725,911,15,5,-.4)
    oval('ffda94',846,815,30,5,-.13)
    for x,y,w in [(863,870,24),(902,852,10),(373,933,17),(414,955,8)]:
        oval('542427',x,y,w,w*.44)
        oval('ffdd93',x-w*.25,y-2,w*.33,2)


def mug():
    handle=((714,535),(655,349,870,317,877,488))
    for color,width in [(ink,72),('bd1835',53),('ff423c',36)]:
        stroke(color,width,*handle)
    stroke('ffb98e',9,(721,434),(736,403,767,394,789,398))
    paint(ink,(635,508),(854,438),(965,406,1044,686,944,729),
          (722,806),(635,508))
    paint('bd1835',(645,516),(858,448),(954,424,1029,681,936,720),(719,795))
    paint('f92b35',(645,516),(858,448),(926,427,986,578,956,645),(716,731))
    stroke('ff7860',26,(716,535),(859,486))
    stroke('fff0c8',10,(757,520),(823,498))
    stroke('ff9180',7,(893,465),(936,484,965,575,964,615))
    for color,w,h in [(ink,119,159),('ff433f',109,150),('fff5d5',101,143),
                      (ink,88,130),('bd765c',79,121)]:
        oval(color,680,654,w,h,-.33)
    oval('793932',698,648,58,108,-.33)
    paint('482124',(605,687),(650,650,724,675,764,667),
          (789,754,743,797,808,810),(801,837,669,845,636,811),
          (702,775,625,763,605,687))
    stroke('bf673a',9,(623,691),(663,673,715,693,749,681))
    stroke('ffca7c',6,(642,690),(661,686))
    stroke('a54b2b',12,(741,717),(728,783,692,795,752,806))


def cat():
    for col,w,h in [(ink,226,229),(stripe,215,218)]:
        oval(col,329,619,w,h)
    oval(orange,330,595,187,209)
    oval(cream,335,638,119,164)
    for side in (-1,1):
        for y in (603,652):
            x=330+side*209
            paint('943420',(x,y-17),(x-side*64,y),(x,y+18))
    tail=((171,651),(62,709,50,834,164,851),(205,858,248,859,278,855))
    for col,width in [(ink,107),(orange,85)]:
        stroke(col,width,*tail)
    for x,y,a in [(125,695,.64),(101,757,.13),(117,817,-.68),(179,851,-1.47)]:
        oval(stripe,x,y,39,14,a)
    stroke(cream,81,(241,856),(278,855))
    for x in (280,395):
        stroke(ink,114,(x,592),(x,791))
        stroke(orange,96,(x,588),(x,791))
        for y in (662,706):
            d=-1 if x<330 else 1
            paint(stripe,(x+47*d,y-16),(x-9*d,y),(x+47*d,y+16))
        oval(ink,x,809,63,51)
        oval(cream,x,809,54,42)
        for a in (-17,17):
            stroke(ink,6,(x+a,849),(x+a,831))
    # One continuous contour for ears and cheeks.
    head=((86,273),(65,165,73,54,102,49),(137,41,216,110,241,140),
          (286,125,373,125,416,140),(464,88,540,27,558,54),
          (579,87,581,221,561,273),(669,470,513,564,325,562),
          (126,564,-8,464,86,273))
    paint(orange,*head)
    paint('ffbc49',(93,232),(61,20,104,10,241,140),(162,164,144,177,93,232))
    paint('ffcb66',(221,151),(296,104,430,134,455,161),(378,143,302,145,221,151))
    for side in (-1,1):
        def mirror(x,y):
            return (325+side*(x-325),y)
        paint('ad3926',mirror(105,220),mirror(109,82),mirror(208,155))
        paint('ff8e78',mirror(111,227),mirror(119,103),mirror(211,166))
        for y in (358,414):
            x=61 if y==358 else 66
            paint(stripe,mirror(x,y-20),mirror(137,y),mirror(x,y+21))
    for x,dx,h in [(252,24,201),(325,0,226),(398,-24,201)]:
        paint(stripe,(x-23,141),(x+dx,h+13,x+dx,h+13,x+23,141))
    paint(cream,(118,480),(175,410,269,417,325,436),
          (416,405,492,434,535,485),(433,593,213,573,118,480))
    stroke(ink,12,*head)
    for x in (218,432):
        oval(ink,x,335,103,114)
        oval('fffdf1',x,335,93,104)
        oval('30202a',x-31,312,55,72)
        oval('fffdf1',x-51,275,17,20)
        oval('fffdf1',x-11,334,7,8)
        oval('ff8161',x-18 if x<325 else x+18,451,32,12)
    stroke(ink,10,(170,213),(182,200,200,194,215,195))
    stroke(ink,10,(435,195),(453,194,470,203,480,214))
    paint(ink,(300,424),(294,404,354,404,350,424),(325,448))
    oval('ff967b',325,420,14,6)
    stroke(ink,8,(325,441),(325,460))
    stroke(ink,8,(295,466),(307,466,318,465,325,460),(333,465,343,466,355,466))
    for side in (-1,1):
        for y,dy in [(435,-23),(461,24)]:
            stroke(ink,7,(325+side*190,y),(325+side*301,y+dy))


def print_mark():
    dark='341820'
    paint(dark,(557,890),(545,877,567,844,589,847),
          (605,847,644,876,626,890),(611,903,604,884,587,891),
          (576,894,565,898,557,890))
    for x,y,a in [(545,850,-.55),(567,829,-.22),(597,824,.08),(625,839,.4)]:
        oval(dark,x,y,11,16,a)


def chunk(kind,data):
    return (struct.pack('>I',len(data))+kind+data+
            struct.pack('>I',zlib.crc32(kind+data)&0xffffffff))


def save(filename):
    raw=bytearray()
    for y in range(W):
        raw.append(0)
        start=y*S*N*3
        channels=[]
        for c in range(3):
            rows=[pixels[start+j*N*3+i*3+c:start+(j+1)*N*3:S*3]
                  for j in range(S) for i in range(S)]
            channels.append(bytes(sum(group)//(S*S) for group in zip(*rows)))
        for rgb in zip(*channels):
            raw.extend(rgb)
    with open(filename,'wb') as out:
        out.write(b'\x89PNG\r\n\x1a\n')
        out.write(chunk(b'IHDR',struct.pack('>IIBBBBB',W,W,8,2,0,0,0)))
        out.write(chunk(b'IDAT',zlib.compress(raw,9)))
        out.write(chunk(b'IEND',b''))


if __name__=='__main__':
    kitchen()
    spill()
    mug()
    cat()
    print_mark()
    directory=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
    os.makedirs(directory,exist_ok=True)
    save(os.path.join(directory,'entry.png'))
