import json
s=open('/home/claude/nndev-repo/index.html',encoding='utf-8').read()
i=s.find('const PIN=');j=s.find('};',i);PIN=json.loads(s[i+10:j+1])
K=700;C=0.862;X0=77.95;Y0=31.15;OX=50;OY=130
def P(lat,lon):return (OX+(lon-X0)*C*K, OY+(Y0-lat)*K)
NUD={'ઓખીમઠ':(18,14)}
def pp(name):
    x,y=P(*PIN[name]);dx,dy=NUD.get(name,(0,0));return (x+dx,y+dy)
# extra town coords (approx, only for road shape / small grey dots)
T={'દેહરાદૂન':(30.316,78.032),'બરકોટ':(30.81,78.21),'દેવપ્રયાગ':(30.146,78.598),'શ્રીનગર':(30.222,78.78),'રુદ્રપ્રયાગ':(30.284,78.98),
 'કર્ણપ્રયાગ':(30.26,79.215),'ચમોલી':(30.40,79.32),'પીપલકોટી':(30.42,79.43),'સોનપ્રયાગ':(30.62,79.02),'ચમ્બા':(30.35,78.40),'ધરાસૂ':(30.52,78.37),'હર્ષિલ':(31.04,78.74),'પાંડુકેશ્વર':(30.65,79.55)}
def road(names):
    pts=[]
    for n in names:
        pts.append(P(*T[n]) if n in T else pp(n))
    return pts
def path(pts):
    d='M%.0f %.0f'%pts[0]
    for a,b in zip(pts,pts[1:]):
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        d+=' Q%.0f %.0f %.0f %.0f'%(a[0],a[1],mx,my)
    d+=' L%.0f %.0f'%pts[-1]
    return d
roads=[ # solid motor roads
 ['હરિદ્વાર','ઋષિકેશ','દેવપ્રયાગ','શ્રીનગર','રુદ્રપ્રયાગ','કર્ણપ્રયાગ','ચમોલી','પીપલકોટી','ગરુડ ગંગા','જોશીમઠ','બદ્રીનારાયણ'],
 ['રુદ્રપ્રયાગ','ગુપ્ત કાશી','સોનપ્રયાગ','ગૌરીકુંડ'],
 ['ગુપ્ત કાશી','ઓખીમઠ'],
 ['સોનપ્રયાગ','ત્રિયુગીનારાયણ'],
 ['કર્ણપ્રયાગ','આદિ બદ્રી'],
 ['જોશીમઠ','ભવિષ્ય બદ્રી'],
 ['ઋષિકેશ','ચમ્બા','ધરાસૂ','ઉત્તરકાશી'],
 ['ઋષિકેશ','દેહરાદૂન','લાખામંડળ','બરકોટ','યમુનોત્રી'],
 ['બરકોટ','ધરાસૂ'],
 ['ઉત્તરકાશી','હર્ષિલ','ગંગોત્રી'],
]
trek=[['ગૌરીકુંડ','કેદારનાથ']]
rivers=[ # approx, light
 [(30.99,78.95),(30.85,78.70),(30.73,78.44),(30.52,78.37),(30.35,78.40),(30.146,78.598),(30.10,78.29),(29.96,78.17)],
 [(30.78,79.45),(30.55,79.56),(30.40,79.32),(30.26,79.215),(30.284,78.98),(30.222,78.78),(30.146,78.598)],
 [(30.99,78.46),(30.81,78.21),(30.65,78.07),(30.32,78.03)],
 [(30.735,79.067),(30.52,79.03),(30.284,78.98)]]
# labels: name,key,dx,dy,anchor
L=[('હરિદ્વાર','હરિદ્વાર',14,22,'start'),('ઋષિકેશ','ઋષિકેશ',-14,-10,'end'),('લાખામંડળ','લાખામંડળ',-14,6,'end'),('યમુનોત્રી','યમુનોત્રી',-6,-30,'middle'),
 ('ઉત્તરકાશી','ઉત્તરકાશી',-14,6,'end'),('ગંગોત્રી','ગંગોત્રી',0,-34,'middle'),('ગૌરીકુંડ','ગૌરીકુંડ',18,30,'start'),('કેદારનાથ','કેદારનાથ',0,-34,'middle'),
 ('ત્રિયુગીનારાયણ','ત્રિયુગીનારાયણ',-20,-10,'end'),('ગુપ્તકાશી','ગુપ્ત કાશી',-14,8,'end'),('ઓખીમઠ','ઓખીમઠ',14,26,'start'),('આદિ બદ્રી','આદિ બદ્રી',14,6,'start'),
 ('ભવિષ્ય બદ્રી','ભવિષ્ય બદ્રી',14,34,'end'),('જોશીમઠ','જોશીમઠ',14,22,'start'),('બદ્રીનારાયણ','બદ્રીનારાયણ',0,-34,'middle'),('ગરુડ ગંગા','ગરુડ ગંગા',-16,34,'end')]
DHAM={'યમુનોત્રી','ગંગોત્રી','કેદારનાથ','બદ્રીનારાયણ'}
town_lbl={'દેહરાદૂન':(-8,4,'end'),'બરકોટ':(-10,-6,'end'),'દેવપ્રયાગ':(0,-14,'middle'),'શ્રીનગર':(0,-14,'middle'),'રુદ્રપ્રયાગ':(-6,-14,'end'),'કર્ણપ્રયાગ':(10,-8,'start'),'ચમોલી':(-10,22,'end'),'ધરાસૂ':(10,-8,'start'),'ચમ્બા':(10,4,'start')}
# km labels: (from,to,text,dx,dy)
KM=[('હરિદ્વાર','ઋષિકેશ','૨૫ કિમી',-8,-4,'end'),('ઋષિકેશ','દેવપ્રયાગ','૭૨ કિમી',0,30,'middle'),('દેવપ્રયાગ','શ્રીનગર','૩૬ કિમી',0,30,'middle'),('શ્રીનગર','રુદ્રપ્રયાગ','૩૬ કિમી',0,30,'middle'),
 ('રુદ્રપ્રયાગ','ગુપ્ત કાશી','૪૫ કિમી',-12,6,'end'),('ગુપ્ત કાશી','ગૌરીકુંડ','૩૩ કિમી',-20,10,'end'),('ગૌરીકુંડ','કેદારનાથ','૧૬ કિમી ચાલવું',30,-14,'start'),
 ('રુદ્રપ્રયાગ','કર્ણપ્રયાગ','૩૨ કિમી',0,32,'middle'),('ચમોલી','જોશીમઠ','૬૫ કિમી',-14,-10,'end'),('જોશીમઠ','બદ્રીનારાયણ','૪૫ કિમી',12,6,'start'),('ઉત્તરકાશી','ગંગોત્રી','૧૦૦ કિમી',0,-10,'middle')]
def M(a,b):
    pa=P(*T[a]) if a in T else pp(a);pb=P(*T[b]) if b in T else pp(b);return ((pa[0]+pb[0])/2,(pa[1]+pb[1])/2)
W=1200;H=1140
o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="FreeSans,\'Noto Sans Gujarati\',sans-serif">',
'<defs><radialGradient id="bg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="#fbf3e2"/><stop offset="1" stop-color="#eadbbb"/></radialGradient></defs>',
f'<rect width="{W}" height="{H}" fill="url(#bg)"/><rect x="14" y="14" width="{W-28}" height="{H-28}" rx="18" fill="none" stroke="#b78b3a" stroke-width="3"/>',
'<text x="600" y="78" text-anchor="middle" font-size="44" font-weight="700" fill="#5b2a6e">ઉત્તરાખંડ યાત્રા માર્ગ</text>',
'<text x="600" y="108" text-anchor="middle" font-size="20" fill="#7a5a2a">હરિદ્વાર → ચાર ધામ અને પંચ બદ્રી → હરિદ્વાર</text>']
# faint mountains along top
import random;random.seed(3)
for k in range(14):
    x=60+k*80;y=170+random.randint(-10,25);h=random.randint(40,75)
    o.append(f'<path d="M{x-45} {y+h} L{x} {y} L{x+45} {y+h}Z" fill="#e3d3b0" opacity=".55"/>')
for r in rivers:
    o.append(f'<path d="{path([P(*q) for q in r])}" fill="none" stroke="#9fc3dc" stroke-width="7" stroke-linecap="round" opacity=".7"/>')
for r in roads:
    o.append(f'<path d="{path(road(r))}" fill="none" stroke="#2a1d1d" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
for r in trek:
    o.append(f'<path d="{path(road(r))}" fill="none" stroke="#2a1d1d" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/>')
# trek yamunotri from barkot janki chatti: dotted short (approx)
for n,(dx,dy,a) in town_lbl.items():
    x,y=P(*T[n]);o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#8a7a66"/><text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{a}" font-size="16" fill="#6e5f4d">{n}</text>')
for a,b,t,dx,dy,an in KM:
    x,y=M(a,b);o.append(f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{an}" font-size="15" fill="#444" stroke="#fbf3e2" stroke-width="4" paint-order="stroke">{t}</text>')
for nm,k,dx,dy,an in L:
    x,y=pp(k);dham=nm in DHAM
    r=17 if dham else 11
    o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r+5}" fill="#fff" opacity=".9"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#c4262e" stroke="{"#c99a2e" if dham else "#7a1218"}" stroke-width="{4 if dham else 2}"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{r/3:.0f}" fill="#fff"/>')
    o.append(f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{an}" font-size="{27 if dham else 21}" font-weight="700" fill="#2b1840" stroke="#fbf3e2" stroke-width="5" paint-order="stroke">{nm}</text>')
# delhi arrow
hx,hy=pp('હરિદ્વાર')
o.append(f'<path d="M{hx-40:.0f} {hy+60:.0f} L{hx:.0f} {hy+6:.0f}" stroke="#2a1d1d" stroke-width="5" stroke-linecap="round"/><text x="{hx-46:.0f}" y="{hy+84:.0f}" text-anchor="middle" font-size="21" font-weight="700" fill="#2b1840" stroke="#fbf3e2" stroke-width="5" paint-order="stroke">દિલ્હી</text><text x="{hx-46:.0f}" y="{hy+106:.0f}" text-anchor="middle" font-size="15" fill="#444">૨૨૦ કિમી</text>')
# compass
o.append('<g transform="translate(1090,1000)"><circle r="46" fill="#fbf3e2" stroke="#8a6a2a" stroke-width="3"/><path d="M0 -40 L9 0 L0 40 L-9 0Z" fill="#8a6a2a"/><path d="M-40 0 L0 -7 L40 0 L0 7Z" fill="#c9a24e"/><text y="-52" text-anchor="middle" font-size="20" font-weight="700" fill="#5b2a6e">N</text></g>')
# legend
o.append('<g transform="translate(850,960)" font-size="18" fill="#333"><line x1="0" y1="0" x2="50" y2="0" stroke="#2a1d1d" stroke-width="5"/><text x="62" y="6">મોટર માર્ગ</text><line x1="0" y1="34" x2="50" y2="34" stroke="#2a1d1d" stroke-width="4" stroke-dasharray="2 9" stroke-linecap="round"/><text x="62" y="40">પગપાળા</text><circle cx="25" cy="68" r="10" fill="#c4262e" stroke="#c99a2e" stroke-width="4"/><text x="62" y="74">ચાર ધામ</text></g>')
o.append('<text x="600" y="1096" text-anchor="middle" font-size="15" fill="#7a6a55">સ્થળ-સ્થાન પિન મુજબ; રસ્તા અને અંતર આશરે, નકશો માપ પ્રમાણે નથી.</text><text x="600" y="1117" text-anchor="middle" font-size="15" fill="#7a6a55">અડોઅડ સ્થળ (ગુપ્તકાશી–ઓખીમઠ) વાંચવા સહેજ અલગ દેખાડ્યાં છે.</text></svg>')
open('uttarakhand_map.svg','w',encoding='utf-8').write('\n'.join(o))
