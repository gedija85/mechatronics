"""Rebuild the preliminary A3 dimensioned drawing set: python3 drawings/make_drawings.py"""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, Color, white
from reportlab.lib.pagesizes import A3, landscape
from pathlib import Path
import math
OUT=Path(__file__).parent/'window_cleaning_robot_dimensioned.pdf'
W,H=landscape(A3)
c=canvas.Canvas(str(OUT),pagesize=(W,H))
c.setTitle('Three-module window-cleaning robot | Preliminary dimensioned layout')
c.setAuthor('Mechanical design study | Based on supplied analytical report')
INK=HexColor('#243744'); BLUE=HexColor('#246ca0'); LIGHT=HexColor('#eaf1f5'); GREY=HexColor('#90a4ae'); ORANGE=HexColor('#a95921')
def line(x,y,X,Y,col=INK,w=.6,dash=None):
 c.setStrokeColor(col); c.setLineWidth(w); c.setDash(dash or []); c.line(x,y,X,Y); c.setDash([])
def rect(x,y,w,h,fill=None,col=INK,lw=.6):
 c.setStrokeColor(col); c.setLineWidth(lw)
 if fill:c.setFillColor(fill)
 c.rect(x,y,w,h,stroke=1,fill=int(fill is not None))
def text(x,y,t,size=8,col=INK,bold=False,align='left'):
 c.setFillColor(col); c.setFont('Helvetica-Bold' if bold else 'Helvetica',size)
 {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,str(t))
def circle(x,y,r,fill=None):
 c.setStrokeColor(INK); c.setLineWidth(.6)
 if fill:c.setFillColor(fill)
 c.circle(x,y,r,stroke=1,fill=int(fill is not None))
def arrow(x,y,dx,dy):
 n=math.hypot(dx,dy); ux,uy=dx/n,dy/n
 line(x,y,x+ux*4-uy*1.4,y+uy*4+ux*1.4,BLUE,.5)
 line(x,y,x+ux*4+uy*1.4,y+uy*4-ux*1.4,BLUE,.5)
def dh(x1,x2,y,origin,label):
 for x in (x1,x2):line(x,origin,x,y+(-4 if y<origin else 4),GREY,.35)
 line(x1,y,x2,y,BLUE,.45);arrow(x1,y,1,0);arrow(x2,y,-1,0)
 text((x1+x2)/2,y+5,label,8,BLUE,align='center')
def dv(y1,y2,x,origin,label):
 for y in (y1,y2):line(origin,y,x+(-4 if x<origin else 4),y,GREY,.35)
 line(x,y1,x,y2,BLUE,.45);arrow(x,y1,0,1);arrow(x,y2,0,-1)
 c.saveState();c.translate(x-5,(y1+y2)/2);c.rotate(90);text(0,0,label,8,BLUE,align='center');c.restoreState()
def leader(x,y,X,Y,label):
 line(x,y,X,Y,BLUE,.45);circle(x,y,1.1,BLUE);text(X+4,Y-2,label,8,BLUE)
def header(n,title,sub):
 rect(22,22,W-44,H-44)
 rect(22,H-88,W-44,66,LIGHT,col=LIGHT)
 text(40,H-49,'THREE-MODULE WINDOW-CLEANING ROBOT',17,bold=True)
 text(40,H-70,title,11,BLUE,bold=True)
 text(W-40,H-48,'PRELIMINARY DESIGN',10,ORANGE,True,'right')
 text(W-40,H-67,'A3  /  mm  /  VECTOR PDF',8,align='right')
 text(40,96,sub,8)
 line(22,80,W-22,80)
 text(38,61,'AASTU | Electromechanical Engineering',9,bold=True)
 text(38,44,'Advisor: Mr. Molla Wudyee  |  Source: supplied analytical sizing report',8)
 text(620,61,'NOT FOR FABRICATION / LOAD CERTIFICATION',9,ORANGE,True)
 text(620,44,'Baseline: 8.40 kg | Dimensions govern; do not scale from screen.',8)
 text(W-39,59,f'MECH-WCR-{n:02d}',11,bold=True,align='right')
 text(W-39,42,f'SHEET {n} OF 3  |  REV A',8,align='right')
def label(x,y,title,sub=''):
 text(x,y,title,10,bold=True);text(x,y-14,sub,8,GREY)
def note(x,y,title,rows,width=330):
 rect(x,y-len(rows)*16-33,width,len(rows)*16+33,LIGHT,col=LIGHT)
 text(x+12,y-18,title,10,BLUE,True)
 for i,row in enumerate(rows):text(x+12,y-37-i*16,row,8)
def top_module(x,y,s,center=False):
 # Footprint 357 along rack X, 367 in Y. Chamber shown centered.
 rect(x,y,357*s,367*s,white)
 offx=(357-307)/2*s;offy=(367-307)/2*s
 rect(x+offx,y+offy,307*s,307*s,LIGHT)
 rect(x+(357-277)/2*s,y+(367-277)/2*s,277*s,277*s,white)
 for sy in (y+5*s,y+342*s):
  for sx in (x+65*s,x+232*s):rect(sx,sy,60*s,20*s,INK)
 # Wiping strips at X edges, diagrammatic.
 for sx in (x,x+332*s):rect(sx,y+30*s,25*s,307*s,HexColor('#d5e4ec'))
 if center:rect(x+105*s,y+125*s,147*s,117*s,LIGHT)
def front_module(x,y,s):
 rect(x,y,357*s,4*s,LIGHT)
 rect(x+25*s,y+4*s,307*s,22*s,LIGHT)
 for sx in (x+50*s,x+295*s):
  rect(sx,y+24*s,12*s,48*s,LIGHT);rect(sx-4*s,y+58*s,20*s,35*s,LIGHT)
 rect(x+32*s,y+93*s,293*s,12*s,LIGHT)
 # all internals illustrative, no hardware dimensions asserted
 line(x+178.5*s,y+26*s,x+178.5*s,y+93*s,GREY,.45,dash=[3,2])
header(1,'01 / OVERALL ARRANGEMENT','Orthographic envelope study; third-angle view placement. Internal hardware is schematic, not manufacturing geometry.')
s=.47;x=108;y=445;L=1818*s;cy=y+367*s/2
for xx,cc in ((x+333.5*s,False),(x+730.5*s,True),(x+1127.5*s,False)):top_module(xx,y,s,cc)
# Frame centered about fixed middle module; twin rails indicative only.
for yy in (cy-48*s,cy+8*s):rect(x,yy,L,40*s,HexColor('#dce6eb'))
line(x,cy,x+L,cy,GREY,.4,[5,3])
centers=[x+512*s,x+909*s,x+1306*s]
for i,xx in enumerate(centers):text(xx,y+367*s+13,['M1 / END','M2 / SUPPLY','M3 / END'][i],8,BLUE,True,'center')
dh(x,x+L,686,cy,'1818  FRAME LENGTH')
a=x+333.5*s;b=x+1484.5*s
dh(a,b,416,y,'1151  PARKED MODULE ENVELOPE (REPORT)')
dh(centers[0],centers[1],392,y,'397 nominal centres');dh(centers[1],centers[2],392,y,'397 nominal centres')
dv(y,y+367*s,x+L+35,x+1484.5*s,'367 module width')
label(108,736,'TOP VIEW','Scale 1:6.03 at A3 | Parked, all modules attached')
# Front envelope
fy=190
for xx in (x+333.5*s,x+730.5*s,x+1127.5*s):front_module(xx,fy,s)
rect(x,fy+105*s,L,50*s,LIGHT)
dh(x,x+L,167,fy+155*s,'1818 fixed frame - does not retract')
dv(fy,fy+105*s,94,x+333.5*s,'105 claimed module depth*')
label(108,337,'FRONT VIEW','X horizontal; Z outward from glass. Rack is above the illustrative module envelope.')
line(95,fy,x+L+12,fy,BLUE,.8);text(x+L+17,fy-3,'GLASS',8,BLUE)
# Right view to side
rx=1002;ry=fy;ss=.35
rect(rx,ry,367*ss,105*ss,LIGHT)
for xx in (rx+40*ss,rx+277*ss):rect(xx,ry+105*ss,50*ss,50*ss,LIGHT)
dh(rx,rx+367*ss,ry-23,ry,'367')
dv(ry,ry+105*ss,rx+367*ss+20,rx+367*ss,'105*')
label(987,337,'RIGHT VIEW','Envelope only / scale 1:8.10')
text(108,124,'*105 mm is the report depth stack only. Frame, rails, motors and mounting offsets are not included or resolved.',9,ORANGE)
c.showPage()
header(2,'02 / ENLARGED MODULE & DRIVE DETAILS','All numeric dimensions below are from the supplied report. Non-dimensioned components are illustrative only.')
# large module top
s=.66;x=115;y=395
top_module(x,y,s)
dh(x,x+357*s,697,y+367*s,'357 overall / X')
dv(y,y+367*s,77,x,'367 overall / Y')
dh(x+25*s,x+332*s,365,y+30*s,'307 chamber outer')
dh(x+40*s,x+317*s,341,y+45*s,'277 effective inner')
leader(x+28*s,y+100*s,385,479,'15 seal border (each side)')
leader(x+10*s,y+220*s,385,544,'25 wiping strip (report)')
leader(x+95*s,y+15*s,385,421,'Wheel: diameter 60 x width 20')
label(115,736,'MODULE / TOP VIEW','Scale 1:4.30 | Identical suction footprints on M1, M2 and M3')
# front dimensioned stack at bottom left
x2=115;y2=166;ss=1.05
front_module(x2,y2,ss)
line(x2-15,y2,x2+357*ss+15,y2,BLUE)
dh(x2,x2+357*ss,y2-23,y2,'357')
dv(y2,y2+105*ss,x2-30,x2,'105*')
label(115,306,'MODULE / FRONT ENVELOPE','Scale 1:2.70 | Actuator placement shown diagrammatically')
# right hand enlarged gear detail
label(650,736,'DETAIL A / RACK & PINION','Illustrative mesh | Module 2, 20 teeth, 20-degree pressure angle')
gx=830;gy=571;r=55
# tooth outline approximate 20 teeth
pts=[]
for i in range(80):
 a=i*2*math.pi/80;rr=r+(5 if i%4 in (1,2) else -3);pts.append((gx+rr*math.cos(a),gy+rr*math.sin(a)))
p=c.beginPath();p.moveTo(*pts[0])
for pt in pts[1:]:p.lineTo(*pt)
p.close();c.setStrokeColor(INK);c.setFillColor(LIGHT);c.drawPath(p,stroke=1,fill=1)
circle(gx,gy,12,white);c.setDash([4,3]);circle(gx,gy,r);c.setDash([])
# rack schematic bottom mesh
rect(650,gy-r-23,375,14,LIGHT)
for xx in range(650,1020,17):
 line(xx,gy-r-9,xx+4,gy-r-3);line(xx+4,gy-r-3,xx+10,gy-r-3);line(xx+10,gy-r-3,xx+14,gy-r-9)
dh(gx-r,gx+r,gy+98,gy,'40 pitch diameter')
leader(gx+20,gy+20,957,625,'20 teeth')
text(650,471,'Steel rack / pinion | Face width 10 mm | Traverse: >=0.30 N m @ 50 rpm',9)
note(650,432,'REPORTED DEPTH STACK - NOT A CLOSED ASSEMBLY',[ '20 frame protrusion + 4 chamber wall + 8 seal compression', '+ 70 retracted actuator + 3 shell = 105 mm claimed depth.', '70 mm retracted / 50 mm stroke actuator needs supplier verification.', '50 x 50 x 4 frame, rails and motor envelope still need packaging.', 'Seal: 8 mm is 53% of 15 mm, not exactly 50%.'],470)
note(650,281,'HARDWARE CALLOUTS',[ 'Main frame: Al 6061-T6, 50 x 50 x 4, length 1818.', 'Lift: stroke 50; centre 120 N; ends 75-100 N (report).', 'Drive: 6 geared motors, >=1.60 N m @ 35-40 rpm.', 'Holder: paired 6002-2RS, 15 mm shaft, 35 mm spacing.', 'Inner chamber 277 x 277; outer 307 x 307; 3 modules.'],470)
c.showPage()
header(3,'03 / MOTION ENVELOPE & DESIGN CHECKS','Layout guidance only. A safety tether, independent fall protection and verified adhesion are required before vertical testing.')
label(70,738,'RACK TRAVEL / CENTRELINE DIAGRAM','X coordinates relative to the fixed centre module. Module rectangles are 357 mm long; Y is compressed for clarity.')
s=.52;cx=640;yy=581
# frame
rect(cx-909*s,yy+32,1818*s,15,LIGHT)
for pos,name in ((-397,'M1 parked'),(0,'M2 fixed'),(397,'M3 parked')):
 xx=cx+pos*s;rect(xx-178.5*s,yy-27,357*s,54,white);line(xx,yy-32,xx,yy+57,BLUE,.4,[3,3]);text(xx,yy-7,name,9,bold=True,align='center')
# extension ghosts
for pos in (-809,809):
 xx=cx+pos*s;c.setDash([5,3]);rect(xx-178.5*s,yy-27,357*s,54,col=BLUE);c.setDash([])
 text(xx,yy-45,'END EXTENDED',8,BLUE,align='center')
dh(cx-809*s,cx-397*s,685,yy+28,'412 rack stroke')
dh(cx,cx+809*s,655,yy+30,'809 max centre reach')
dh(cx-909*s,cx+909*s,494,yy-28,'1818 FRAME / overall extended module span = 1975')
text(70,456,'Parked module span: 1151 mm. Fixed frame span: 1818 mm. The robot as drawn cannot fit wholly within a 1200-1500 mm pane.',11,ORANGE,True)
# lower columns
note(60,429,'CROSSING SEQUENCE / REPORT INTENT',[ '1. All three modules attached: clean one vertical lane.', '2. Vent one end module; verify residual pressure <=100 Pa.', '3. Lift 40 mm required (50 mm selected stroke); traverse 412.', '4. Reattach and verify pressure before releasing another module.', '5. Lift centre; reposition frame using anchored outer modules.', '6. Reattach centre, then transfer the remaining end module.', 'A validated force balance and interlocks are mandatory.', 'Only one module may be released at a time.'],520)
note(610,429,'KEY DIMENSIONS / QUICK REFERENCE',[ 'Module X x Y: 357 x 367 mm (all three).', 'Chamber inner / outer: 277 square / 307 square.', 'Nominal parked centres: -397, 0, +397 mm.', 'Extreme end centres: -809 and +809 mm.', 'Fixed frame ends: -909 and +909 mm.', 'Parked module edges: +/-575.5 mm.', 'Extended module edges: +/-987.5 mm.', 'Frame section: 50 x 50 x 4 mm; quantity/layout unresolved.'],520)
text(73,221,'RESOLVE BEFORE CAD RELEASE',11,ORANGE,True)
rows=[
'01  Mass: 8.40 kg excludes an allocated frame mass; 11.50 kg optimized and 14.60 kg audit cases are not sized here.',
'02  LC2 balance: R3 = 17.66 - 17.66(809/397) = -18.33 N; R2 = 100.74 N. A 60/40 adhesion split is not verified.',
'03  Lift is along Z, gravity along -Y. Lift and guide loads require a directional free-body model; ratings are report selections.',
'04  Depth, overall pane fit, blower flow/leakage, friction, bearing mounts and frame/rail packaging require verification.'
]
for i,t in enumerate(rows):text(73,200-i*19,t,8.6)
c.showPage();c.save()
print(OUT)
