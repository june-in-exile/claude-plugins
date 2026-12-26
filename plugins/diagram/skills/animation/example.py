import cairocffi as cairo, subprocess, sys, math
W,H,FPS=1280,720,30
def C(h,a=1): return (int(h[1:3],16)/255,int(h[3:5],16)/255,int(h[5:7],16)/255,a)
BG,TXT,MUT,B,V,T,A,CARD='#0b0b0f','#eeeef3','#8a8a98','#5ea8ff','#a78bfa','#34d8a8','#f2b552','#17171d'
def cl(x): return max(0,min(1,x))
def p(t,a,b): x=cl((t-a)/(b-a)); return x*x*(3-2*x)
def lerp(a,b,k): return a+(b-a)*k
def back(x): return 1+2.7*(x-1)**3+1.7*(x-1)**2 if 0<x<1 else cl(x)
def rr(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,a in ((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
        c.arc(cx,cy,r,math.radians(a),math.radians(a+90))
    c.close_path()
def text(c,x,y,s,size=24,col=TXT,a=1,bold=False):
    if a<=0.01: return
    c.select_font_face('Noto Sans',0,1 if bold else 0); c.set_font_size(size)
    e=c.text_extents(s); c.set_source_rgba(*C(col,a)); c.move_to(x-e[4]/2,y+size*.36); c.show_text(s)
def box(c,x,y,w,h,col,a=1,fill=.16,r=12,glow=0):
    if a<=0.01: return
    if glow>0:
        for i in (3,2,1):
            rr(c,x-w/2-i*4,y-h/2-i*4,w+i*8,h+i*8,r+i*4); c.set_source_rgba(*C(col,.07*glow*a)); c.fill()
    rr(c,x-w/2,y-h/2,w,h,r); c.set_source_rgba(*C(CARD,a)); c.fill_preserve()
    c.set_source_rgba(*C(col,fill*a)); c.fill_preserve(); c.set_source_rgba(*C(col,.85*a)); c.set_line_width(2); c.stroke()
def tok(c,x,y,s,col=B,w=54,h=44,a=1,size=20,glow=0):
    box(c,x,y,w,h,col,a,.2,9,glow); text(c,x,y,s,size,TXT,a,True)
def line(c,x1,y1,x2,y2,col,k=1,a=1,wd=3):
    if k<=0 or a<=0: return
    c.set_source_rgba(*C(col,a)); c.set_line_width(wd); c.move_to(x1,y1); c.line_to(lerp(x1,x2,k),lerp(y1,y2,k)); c.stroke()

CORE=[175,485,795,1105]
def rowx(i): return 100+i*72
def splitx(i): return 92+i*68+(i//4)*26
def corex(i): return CORE[i//4]-99+(i%4)*66
vals=['1000']+['1']*15

def caption(c,t):
    caps=[(0,6,'1. One output number: 16 products, all added up'),
          (6,10.5,'2. The kernel (software) cuts the long sum into 4 chunks'),
          (10.5,15,'3. 4 tensor cores (hardware) appear, one chunk each'),
          (15,23.5,'4. Inside a core the order of additions is fixed in circuitry'),
          (23.5,31,'5. Kernel A adds the 4 subtotals one after another'),
          (31,38,'6. Same 4 subtotals: Kernel B merges them in pairs'),
          (38,45,'A different order of addition gives a different answer')]
    for a,b,s in caps:
        al=p(t,a,a+.5)*(1-p(t,b-.4,b)) if b<45 else p(t,a,a+.5)
        text(c,640,54+12*(1-p(t,a,a+.6)),s,32,TXT,al,True)
    text(c,640,698,'Illustrative: every sum keeps 3 significant digits; chunking and addition order are simplified, not a real chip spec',15,MUT)

def frame(c,t):
    c.set_source_rgba(*C(BG)); c.paint(); caption(c,t)
    split=p(t,6.6,8.2); fly=p(t,11.4,13.4)
    mul=p(t,3.2,4.8)
    text(c,640,480,'exact value = 1015',30,A,p(t,4.6,5.2)*(1-p(t,6,6.5)),True)
    text(c,640,190,'a row of A',20,MUT,p(t,.3,1)*(1-p(t,3,3.6)))
    text(c,640,440,'a column of B',20,MUT,p(t,.8,1.5)*(1-p(t,3,3.6)))
    # kernel bar
    ka=p(t,6,6.7)*(1-p(t,10.6,11.3))
    box(c,640,170,460,70,V,ka,glow=1); text(c,640,170,'Kernel: 4 chunks to 4 cores',24,V,ka,True)
    for g in range(4):
        cx=lerp(splitx(g*4),splitx(g*4+3),.5)
        text(c,cx,390,f'chunk {g+1}',20,V,p(t,8,8.6)*(1-p(t,10.6,11.2)),True)
    # cores
    for g,x in enumerate(CORE):
        k=p(t,10.5+g*.2,11.3+g*.2); s=back(k); gone=1-p(t,23.6,24.6)
        if k>0:
            box(c,x,385,290*s,430*s,T,min(1,k*2)*gone,.06,18,glow=.6)
            text(c,x,192,f'tensor core {g+1}',21,T,k*gone,True)
    # pair sums
    for i in reversed(range(16)):
        g=i//4; j=i%4
        x=lerp(lerp(rowx(i),splitx(i),split),corex(i),fly)
        y=lerp(300,262,fly)
        by=lerp(380,300,mul)
        if mul<1: tok(c,rowx(i),by,'1',B,a=p(t,.9+i*.04,1.3+i*.04)*(1-p(t,4.3,4.8)))
        text(c,rowx(i),340,'×',22,A,p(t,2.4,2.9)*(1-p(t,3.6,4.2)))
        start=16+g*.25
        m=p(t,start,start+1.6)
        tx=CORE[g]+(-66 if j<2 else 66)
        a=p(t,.3+i*.04,.7+i*.04)*(1-p(t,start+1.4,start+1.7))
        tok(c,lerp(x,tx,m),lerp(y,360,m),vals[i],a=a)
    for g,x in enumerate(CORE):
        start=16+g*.25; m1=p(t,start+1.4,start+1.8); m2=p(t,19.6+g*.2,21+g*.2)
        for side,dx in ((0,-66),(1,66)):
            line(c,x+dx-33,286,x+dx,338,MUT,p(t,start,start+1.4),(1-p(t,23.6,24.3))*.7,2)
            line(c,x+dx+33,286,x+dx,338,MUT,p(t,start,start+1.4),(1-p(t,23.6,24.3))*.7,2)
            line(c,x+dx,382,x,475,MUT,p(t,19.6+g*.2,21+g*.2),(1-p(t,23.6,24.3))*.7,2)
            if g==0 and side==0:
                flip=p(t,18.4,18.9)
                tok(c,lerp(x+dx,x,m2),lerp(360,495,m2),'1001' if flip<.5 else '1000',A if 17.4<t<19.4 else T,w=80,a=m1*(1-p(t,20.7,21)),glow=1-abs(2*p(t,17.6,19.4)-1))
            else:
                tok(c,lerp(x+dx,x,m2),lerp(360,495,m2),'2',T,w=70,a=m1*(1-p(t,20.7+g*.2,21+g*.2)))
    text(c,CORE[0],425,'1001 keeps 3 digits → 1000',17,A,p(t,18,18.5)*(1-p(t,19.4,19.8)),True)
    # subtotals
    sub=['1000','4','4','4']
    u=p(t,23.8,25.4)
    reset=p(t,31,32.2)
    for g,x in enumerate(CORE):
        ap=p(t,20.8+g*.2,21.2+g*.2)
        s='4' if g else ('1002' if t<22.5 else '1000')
        px=lerp(x,[250,450,750,950][g],u); py=lerp(495,185,u)
        tok(c,px,py,s,V,w=110,h=56,a=ap,size=26,glow=p(t,22,22.5)*(1-p(t,23,23.5)) if g==0 else 0)
    text(c,CORE[0],550,'1002 → 1000',20,A,p(t,21.8,22.3)*(1-p(t,23.5,24)),True)
    text(c,640,640,'each core returns a subtotal',22,MUT,p(t,21.5,22)*(1-p(t,23.3,23.8)))
    X=[250,450,750,950]
    # kernel A
    fa=1-p(t,31,31.8)
    nodes=[((X[0],185),(X[1],185),(350,290),'1000',25.6),((350,290),(X[2],185),(550,390),'1000',27),((550,390),(X[3],185),(750,490),'1000',28.4)]
    for l,r,n,s,st in nodes:
        k=p(t,st,st+.9)
        for q in (l,r): line(c,q[0],q[1]+28,n[0],n[1]-28,V,k,fa)
        tok(c,n[0],n[1],s,V,w=110,h=56,a=p(t,st+.8,st+1.1)*fa,size=26)
    rk=p(t,29.6,30.3)
    tok(c,750,600,'output 1000',A,w=230,h=66,a=rk*fa,size=30,glow=rk)
    # kernel B
    fb=1-p(t,38,38.8)
    for l,r,n,s,st in [((X[0],185),(X[1],185),(350,330),'1000',32.4),((X[2],185),(X[3],185),(850,330),'8',32.4),((350,330),(850,330),(600,470),'1010',34.2)]:
        k=p(t,st,st+1)
        for q in (l,r): line(c,q[0],q[1]+28,n[0],n[1]-28,V,k,fb)
        tok(c,n[0],n[1],s,V,w=110,h=56,a=p(t,st+.9,st+1.2)*fb,size=26)
    rk=p(t,35.8,36.5)
    tok(c,600,590,'output 1010',A,w=230,h=66,a=rk*fb,size=30,glow=rk)
    text(c,1080,480,'before: 1000',24,MUT,p(t,36.3,36.9)*fb)
    # ending: subtotal tokens fade behind the comparison
    e=p(t,38.6,39.6)
    if e>0:
        c.rectangle(0,100,W,570); c.set_source_rgba(*C(BG,e)); c.fill()
        for x,n,v,col in ((370,'Kernel A: one by one','1000',V),(910,'Kernel B: in pairs','1010',V)):
            box(c,x,320,440,250,col,e,glow=.5); text(c,x,250,n,28,V,e,True); text(c,x,350,v,96,A,e,True)
        text(c,640,520,'exact value 1015',28,MUT,p(t,39.6,40.2))
        text(c,640,600,'So a verifier must redo the sum in exactly the same order',30,T,p(t,40.6,41.4),True)
DUR=45
def render(t):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H); c=cairo.Context(s); frame(c,t); s.flush(); return s
if len(sys.argv)>1:
    for t in sys.argv[1:]: render(float(t)).write_to_png(f'f{t}.png')
else:
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart','tmp.mp4'],stdin=subprocess.PIPE)
    for n in range(DUR*FPS): ff.stdin.write(bytes(render(n/FPS).get_data()[:]))
    ff.stdin.close(); assert ff.wait()==0
    import os; os.rename('tmp.mp4','kernel-and-tensor-core.mp4')
