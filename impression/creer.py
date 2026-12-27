# Crée les SVG d'impression : logo EAL FIT et dos COACH, en 4 couleurs, fond transparent
import re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W,O=re.findall(r'<path fill="[^"]+" d="([^"]+)"',open('../logo.svg').read())
sub=lambda d:[s+'Z' for s in d.split('Z') if s.strip()]
w,o=sub(W),sub(O)
# sous-tracés blancs : E, A (contour + trou), L, virgule
iA=next(i for i,s in enumerate(w) if s.startswith('M600.4'));vir=w[-1];traits=o[-3:]
SH=.415;H=273
def poly(p,x0):
    P=[(x0+x+(H-y)*SH,205+y,r) for x,y,r in p];n=len(P);d=''
    for i in range(n):
        x,y,r=P[i];q=[]
        for a in(P[i-1],P[(i+1)%n]):
            u,v=a[0]-x,a[1]-y;l=(u*u+v*v)**.5;k=min(r,l*.5)/l;q.append((x+u*k,y+v*k,x+u*k*.45,y+v*k*.45))
        a,b=q;d+=f"{'L' if i else 'M'}{a[0]:.1f} {a[1]:.1f}C{a[2]:.1f} {a[3]:.1f} {b[2]:.1f} {b[3]:.1f} {b[0]:.1f} {b[1]:.1f}"
    return d+'Z'
T,B,s=66,207,114
C=[(0,0,84),(326,0,15),(326,T,15),(s,T,26),(s,B,26),(326,B,15),(326,H,15),(0,H,84)]
Oe=[(0,0,84),(362,0,84),(362,H,84),(0,H,84)];Oi=[(s,T,24),(s,B,24),(362-s,B,24),(362-s,T,24)]
Hh=[(0,0,14),(s,0,14),(s,103,12),(238,103,12),(238,0,14),(352,0,14),(352,H,14),(238,H,14),(238,103+T,12),(s,103+T,12),(s,H,14),(0,H,14)]
g=34;x=0;L=[]
L.append(f'<path d="{poly(C,x)}"/>');x+=326+g
L.append(f'<path d="{poly(Oe,x)}{poly(Oi,x)}"/>');x+=362+g
L.append(f'<path transform="translate({x-524} 0)" d="{w[iA]}{w[iA+1]}"/>');x+=346+g
L.append(f'<path d="{poly(C,x)}"/>');x+=326+g
L.append(f'<path d="{poly(Hh,x)}"/>');x+=352
larg=x+H*SH;k=(larg-8)/1640
COL={'1-blanc-orange':('#ffffff','#ff7600'),'2-noir-orange':('#141414','#ff7600'),'3-blanc':('#ffffff','#ffffff'),'4-noir':('#141414','#141414')}
for n,(c1,c2) in COL.items():
    st=' stroke="#000" stroke-width="8" stroke-linejoin="round"' if n[0]=='1' else ''
    open(f'logo-eal-fit-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="155 189 1945 420" width="1945" height="420"><g fill-rule="evenodd"{st}><path fill="{c1}" d="{W}"/><path fill="{c2}" d="{O}"/></g></svg>')
    open(f'dos-coach-{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-12 193 {larg+24:.0f} 484" width="{larg+24:.0f}" height="484"><g fill-rule="evenodd"><g fill="{c1}">{"".join(L)}</g><g transform="translate({4-218*k:.2f} {512-475*k:.2f}) scale({k:.4f})"><path fill="{c1}" d="{vir}"/><path fill="{c2}" d="{"".join(traits)}"/></g></g></svg>')
