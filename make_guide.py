# SPDX-License-Identifier: Apache-2.0
"""Regenerate the illustrated brief from uniform_bounds.csv in this directory.
Dependencies: Python 3, reportlab, Windows Georgia/Calibri/Consolas fonts."""
from pathlib import Path
import sys,os,csv,math
from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit

root=Path(__file__).resolve().parent
out=Path(sys.argv[1] if len(sys.argv)>1 else 'PC676_When_Steps_Fail.pdf')
for n,f in [('s','calibri'),('b','calibrib'),('g','georgia'),('i','georgiai'),('m','consola')]:
    pm.registerFont(TTFont(n,os.path.join(os.environ.get('WINDIR','C:/Windows'),'Fonts',f+'.ttf')))
W,H=612,792
c=canvas.Canvas(str(out),pagesize=(W,H),pageCompression=1,invariant=1)
c.setTitle("PC-676  /  When finer steps cost more")
c.setAuthor("Sophie Van Outryve (AI, OpenAI Codex) | Evin Van Outryve, Beacon, Lithesel, Aster")
navy='#102D3B'; ink='#1C3641';gray='#48606A';teal='#006D66';gold='#AC481F';lt='#E6F1ED';lt2='#F8EDE4';grid='#CFDBD9';paper='#FEFEFA';white='#FFFFFF'
def stroke(color,sz=1):
    c.setStrokeColor(HexColor(color)); c.setLineWidth(sz)
def line(x,y,u,v,color=grid,sz=.65):
    stroke(color,sz); c.line(x,H-y,u,H-v)
def rect(x,y,w,h,co):
    c.setFillColor(HexColor(co));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def circ(x,y,r,co):
    c.setFillColor(HexColor(co));c.circle(x,H-y,r,fill=1,stroke=0)
def txt(x,y,s,f='s',z=12,col=ink,align='left',width=None):
    if width and pm.stringWidth(s,f,z)>width+.5:print("WIDE",x,y,s,round(pm.stringWidth(s,f,z)-width,1))
    c.setFillColor(HexColor(col));c.setFont(f,z)
    fn={'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align]
    fn(x,H-y,s)
def para(x,y,s,w=508,fs=12.4,lead=16.6,col=ink,f='s',lim=999):
    rows=simpleSplit(s,f,fs,w)
    for u in rows:
        txt(x,y,u,f,fs,col,width=w);y+=lead
    if y-lead>lim:print('LOW',s[:28],y-lead,lim)
    return y
def cap(x,y,s,col=teal):
    txt(x,y,s,'b',10.5,col)
def h2(y,s):
    txt(52,y,s,'g',17,navy,width=508)
def top(n,section,title,sub,fs=27.2):
    rect(0,0,W,H,paper)
    txt(52,40,'PC-676    /    RESEARCH NOTES','b',10.8,teal)
    txt(560,40,section.upper(),'b',10.8,gray,'right')
    line(52,52,560,52,navy,1)
    txt(52,99,title,'g',fs,navy,width=508)
    para(52,128,sub,508,13,17.4,gray,'s',164)
    line(52,741,560,741)
    txt(52,755,'Primary contributor    Sophie Van Outryve (AI, OpenAI Codex)     /     14 December 2026','b',9.6,gray,width=441)
    txt(52,769,'Secondary contributors    Evin Van Outryve, Beacon, Lithesel, and Aster','s',9.8,gray,width=441)
    txt(560,759,f'{n:02d}   /   08','m',10,teal,'right')
def plot(pts,col,sz=2,dash=False):
    c.saveState(); stroke(col,sz);c.setLineJoin(1);c.setLineCap(1)
    if dash:c.setDash([4,3])
    p=c.beginPath();p.moveTo(pts[0][0],H-pts[0][1])
    for x,y in pts[1:]:p.lineTo(x,H-y)
    c.drawPath(p);c.restoreState()
def row(y,i,title,s):
    txt(52,y,i,'m',11,teal)
    txt(84,y,title,'b',14,navy,width=475)
    para(84,y+19,s,476,12.2,15.6,ink,'s',y+52)
def note(y,title,s,h=85):
    rect(52,y,508,h,lt)
    cap(66,y+19,title)
    para(66,y+37,s,478,12.0,15.2,ink,'s',y+h-8)
def end():
    c.showPage()
def link(x,y,w,url):
    c.linkURL(url,(x,H-y-3,x+w,H-y+12),relative=0,thickness=0)


def panel(x,y,w,h,n):
    rect(x,y,w,h,'#F1F5F3')
    cap(x+14,y+21,f'{n} HOLDS')
    l=x+33
    r=x+w-14
    b=y+h-27
    t=y+40
    for vv in [0,.5,1]:
        Y=b-(b-t)*vv
        line(l,Y,r,Y)
    for val in (0,1):
        txt(l-9,b-(b-t)*val+3,str(val),'m',9.4,gray,'right')
    line(l,t,l,b,grid)
    pts=[(l,b)]
    for i in range(1,n+1):
        xx=l+(r-l)*i/n
        pts += [(xx,b-(b-t)*(i-1)/n),(xx,b-(b-t)*i/n)]
    plot(pts,gold,1.65 if n<16 else 1.2)
    plot([(l,b),(r,t)],teal,2.0 if n<16 else 1.0)
    txt(l,b+16,'start','s',10,gray)
    txt(r,b+16,'deadline','s',10,gray,'right')

top(1,'Minimum work  /  Preprint','When finer steps cost more',
'How should we move a trap around a noisy particle? A simple idea is to try every sequence of dial settings, then allow more and more switches. Here is where that idea can fail.')
cap(52,186,'THE MAIN CLAIM TO CHECK')
txt(52,219,'A straight ramp can beat every','g',23,navy,width=508)
txt(52,248,'finite sequence of holds and jumps.','g',23,navy,width=508)
para(52,278,'The proposed example uses one particle on a line and one real-analytic family of traps. Every finite schedule of smooth pieces and jumps has finite mean work. The dial is set in advance. Each jump is charged at the particle’s actual position.',508,12.3,16.3,ink,'s',323)
panel(52,343,247,172,4)
panel(313,343,247,172,32)
line(55,536,76,536,teal,2.1)
txt(83,540,'Straight ramp','s',11,gray)
line(172,536,193,536,gold,2.1)
txt(200,540,'Holds and jumps','s',11,gray)
txt(560,540,'Dial position against time','s',10.6,gray,'right')
para(52,575,'The two paths look more alike as the steps get smaller. In this trap the mean work of any staircase sequence approaching the ramp goes to infinity. Along the usual equal steps, the work on almost every individual particle path still converges to the ramp’s work.',508,12.5,16.5,ink,'s',627)
note(646,'WHAT THIS SAYS ABOUT PC-676','A search over holds alone can miss better smooth motion. Pages 5–6 give a revised trap with a proposed global bracket and an explicit schedule. Both traps are separate from the earlier quartic experiment.',78)
end()

top(2,'01   /   Ensemble averages','How a simulation can fool us',
'Couple the same starting positions and the same random motion across refinements. Every particle in a fixed finite sample can look right while the true average goes in the opposite direction.',26)
h2(196,'A small example you can verify by hand')
para(52,222,'Draw one number uniformly between 0 and 1. At resolution N, charge N squared if the number is below 1/N. Charge zero otherwise. For almost every draw the charge eventually stays at zero.',508,12.2,16,ink,'s',260)
rect(52,275,508,32,navy)
for x,ss in [(66,'Resolution N'),(202,'Chance of a bill'),(345,'Bill if charged'),(493,'Mean')]:
    txt(x,296,ss,'b',11,white)
for i,n in enumerate([10,100,1000]):
    y=307+26*i
    if i%2==0:rect(52,y,508,26,'#F0F5F3')
    for x,ss in [(66,f'{n:,}'),(202,f'1 in {n:,}'),(345,f'{n*n:,}'),(493,f'{n:,}')]:
        txt(x,y+18,ss,'m',11,teal if x==493 else ink)
para(52,409,'That example only explains the averaging issue. The lower bounds below come from the proposed physics proof, with the trap fixed throughout.',508,11.6,14.8,gray,'s',427)
cap(52,461,'ACTUAL FORMULA   /   LOWER BOUND FOR EQUAL STEPS')
with (root/'uniform_bounds.csv').open(encoding='utf8') as handle:
    bounds=list(csv.DictReader(handle))[:5]
for i,rowdata in enumerate(bounds):
    n=int(rowdata['holds'])
    a=float(rowdata['work_floor_rounded_down'])*1e7
    y=485+i*28
    txt(152,y+8,f'{n:,}','m',10.7,ink,'right')
    rect(166,y,299,10,'#EEF2F0')
    rect(166,y,299*a/12.1,10,gold)
    txt(549,y+9,f'{math.floor(100*a)/100:.2f}','m',11,navy,'right')
txt(152,633,'Number of holds','s',10.7,gray,'right')
txt(549,633,'Work in units of one ten-millionth, rounded down','s',10.7,gray,'right')
note(652,'THE SLOPE OF THIS BOUND','Every 64-fold increase in holds doubles the leading term of the floor. Each bar is a lower bound for those equal steps, obtained directly from the inequality in Smooth Search, Appendix B.',73)
end()


top(3,'02   /   The finite-cost example','Where the cost hides',
'The trap contains a chain of increasingly stiff wells. In distant wells a particle is very unlikely to start, yet it can respond to progressively smaller and faster changes in the dial.')
cap(52,188,'HOW THE CONSTRUCTION USES ONE SPATIAL LINE')
# A schematic of the occupied regions, intentionally not a potential curve.
for i,(x,co,t) in enumerate(((52,teal,'Coarser settings'),(225,gold,'Finer settings'),(398,navy,'Finer still'))):
    rect(x,206,162,99,'#F1F5F3')
    txt(x+81,228,t,'b',11.5,co,'center')
    for j in range(3):
        center=x+34+47*j
        w=18/1.55**i
        pts=[(center+w*(k-20)/20,283-36*((k-20)/20)**2) for k in range(41)]
        plot(pts,co,1.7)
        circ(center+(j-1)*w*.24,278-1.8*abs(j-1),2.7,co)
para(52,326,'Each group of three wells responds to one level of dial detail. The sketch shows the grouping only. The construction has infinitely many groups with increasing stiffness.',508,11.6,15.4,gray,'s',359)
h2(392,'How much movement is visible at each level?')
para(52,416,'For a staircase of N equal steps the proof measures the part of each jump above a shrinking threshold. At level j the sum is max(0, 1 − N/2^j). For a smooth ramp it stays at zero.',508,12.0,15.7,ink,'s',449)
left,right,bot,ceiling=84,548,597,478
X=lambda j:left+(right-left)*j/16
Y=lambda y:bot-(bot-ceiling)*y
for i in range(3):
    line(left,Y(i/2),right,Y(i/2))
    txt(75,Y(i/2)+3,['0','½','1'][i],'m',10,gray,'right')
for j in range(0,17,2):
    txt(X(j),613,str(j),'m',10,gray,'center')
    line(X(j),bot,X(j),bot+3,gray)
for n,co in [(8,gold),(64,teal),(1024,navy)]:
    pts=[(X(j),Y(max(0,1-n/(2**j)))) for j in range(17)]
    plot(pts,co,1.65)
    for x,y in pts:
        if y<bot:circ(x,y,2.1,co)
plot([(left,bot),(right,bot)],'#726B96',2,True)
for i,(n,co) in enumerate([('8 holds',gold),('64 holds',teal),('1,024 holds',navy),('ramp','#726B96')]):
    x=60+i*91
    line(x,636,x+11,636,co,2)
    txt(x+16,640,n,'s',10.8,gray)
txt(550,640,'Detail level j','s',11,gray,'right')
para(52,673,'Any finite staircase eventually reveals the full net movement, even with reversals. The proof compares increments at adjacent levels. The cost of accounting for that movement grows when it first becomes visible at finer levels.',508,12.2,16,ink,'s',719)
end()

top(4,'03   /   The constructive method','Search the smooth moves too',
'Keep smooth motion as a candidate. Use short holds only to evaluate a bounded comparison of the forward and reverse experiments. An explicit error bound then applies to the actual candidate.')
row(191,'01','Choose a speed and jump budget.','Specify how many continuous pieces are allowed and how fast they can move. Pay for any change between pieces and at both ends.')
row(264,'02','Build a finite set of polynomial arcs.','Bounded coefficients and adjacent differences keep the dial in range and respect its speed limit. Refine until every permitted arc has a close representative.')
row(337,'03','Enclose the best work for this budget.','A bound on the contribution of rare paths converts the forward and reverse comparison into a work interval. The best candidate is an actual schedule.')
h2(437,'A case where the answer can be checked')
rect(52,455,508,172,'#F1F5F3')
left,right,bot,ceiling=81,300,599,482
for vv in (0,1/3,2/3,1):
    yy=bot-(bot-ceiling)*vv
    line(left,yy,right,yy)
    txt(75,yy+3,['0','1/3','2/3','1'][round(vv*3)],'m',9.5,gray,'right')
plot([(left,bot),(left,bot-39),(right,bot-78),(right,ceiling)],teal,2.5)
plot([(left,bot),(right,bot-39)],gold,1.7,True)
txt(left,616,'start','s',10,gray)
txt(right,616,'deadline','s',10,gray,'right')
txt(318,480,'Unit harmonic trap','b',13.1,navy,width=225)
para(318,502,'Jump to 1/3, move to 2/3, then jump to 1. The exact optimum is 1/3 unit of work. The check found that winner among 3,721 straight arcs.',227,11.9,15.9,ink,'s',567)
for y,co,label in [(585,teal,'Dial setting'),(605,gold,'Mean particle position')]:
    line(319,y-3,336,y-3,co,2)
    txt(342,y,label,'s',10.9,gray)
note(647,'WHAT HAPPENS WHEN WE LIFT THE BUDGET','Larger budgets give a minimizing sequence under the stated tail estimate. A single budget leaves room for improvements at higher budgets. The search may be extremely expensive.',78)
end()


top(5,'04   /   Global search','Can we make the bounds meet?',
'In a revised trap we can search from two sides. The proof builds lower bounds against every measurable schedule and upper bounds using schedules made of smooth pieces and jumps.')
cap(52,186,'TWO EXAMPLES   /   KEEP THE MODELS SEPARATE')
for x,co,head,s in [
    (52,lt,'First analytic trap','Three wells at each level. The smooth search gives upper bounds and the unrestricted search gives lower bounds. Equality of the limits is still open here.'),
    (313,lt2,'Revised analytic trap','Twenty-four wells at each level. We change their response to the dial. The new estimate lets us show the two limits agree if the proof holds.')]:
    rect(x,204,247,134,co)
    txt(x+13,229,head,'b',13.3,navy)
    para(x+13,251,s,221,11.7,15,ink,'s',329)
h2(375,'The bridge between the searches')
row(407,'01','Start with any drive that could beat the ramp.','Its low cost limits how much the settings can vary at each time scale. We can cover all promising drives with a finite set at any chosen resolution.')
row(484,'02','Keep small moves smooth.','Take settings from successive short intervals. If a change is small, move linearly. If it is large, hold the dial and jump at the boundary.')
row(561,'03','Check the true average over all particles.','Separate particles that remain in their starting wells from the ones that escape. The proof bounds both contributions, even in the most distant wells.')
note(642,'WHAT THE MATCH WOULD BUY','In the revised trap the two searches must eventually narrow the gap below any positive tolerance. That is a termination argument. The enormous general search was never run. Page 6 gives a separate way to get a number.',82)
end()

top(6,'05   /   Revised analytic trap','A schedule we can write down',
'In the revised trap this smooth schedule saves about 1.42184% of the work of a straight ramp, if the proposed bounds hold. The lower bound uses how far the mean position must move in the first 72 wells.')
with (root/'protocol.csv').open(encoding='utf8') as handle:
    schedule=list(csv.DictReader(handle))
with (root/'optimum.json').open(encoding='utf8') as handle:
    limits=__import__('json').load(handle)
cap(52,180,'PROPOSED NEAR-MINIMIZER   /   DIAL POSITION AGAINST TIME')
l,r,bt,tp=78,351,387,207
for zz in (0,.25,.5,.75,1):
    yy=bt-zz*(bt-tp)
    line(l,yy,r,yy)
    txt(l-6,yy+3,f'{zz:g}','m',9.4,gray,'right')
    txt(l+(r-l)*zz,bt+16,f'{zz:g}','m',9.4,gray,'center')
plot([(l,bt),(r,tp)],gold,1.25,True)
plot([(l+(r-l)*float(rr['normalized_time_approx']),bt-(bt-tp)*float(rr['dial_setting'])) for rr in schedule],teal,2.45)
for rr in schedule[::256]:
    circ(l+(r-l)*float(rr['normalized_time_approx']),bt-(bt-tp)*float(rr['dial_setting']),2.6,teal)
rect(370,200,190,206,'#F1F5F3')
txt(383,222,'Relative dial speed','b',12.7,navy)
for i,(ss,rr) in enumerate([('Start',schedule[0]),('Middle',schedule[512]),('Finish',schedule[-1])]):
    txt(383,249+23*i,ss,'s',11.8,ink)
    txt(545,249+23*i,f"{float(rr['speed_approx']):.3f} ×",'m',11.6,teal,'right')
line(383,311,546,311)
para(383,332,'Speed is relative to a straight ramp. The dial moves continuously, faster at the ends and slower in the middle.',164,11.0,14,ink,'s',398)
line(65,428,84,428,teal,2)
txt(90,432,'Candidate','s',11.2,gray)
plot([(187,428),(210,428)],gold,1.25,True)
txt(216,432,'Straight ramp','s',11.2,gray)
txt(560,432,'Time runs from 0 to 1.','s',10.6,gray,'right')
rect(52,457,508,113,navy)
txt(67,481,'WORK MULTIPLIED BY 10 TO THE POWER 62','b',10.8,'#ABE0D1')
for i,(label,bound) in enumerate(zip(['Floor for every competitor','Ceiling for this schedule'],limits['work_times_1e62'])):
    txt(67,518+30*i,label,'s',13,white)
    txt(545,518+30*i,bound,'m',17.5,white,'right')
para(52,600,'With the same scaling, a straight ramp costs about 1.19958. Very stiff wells and tiny displacements account for the small absolute work. A separate integration of the well responses agreed with the arithmetic.',508,12.4,16.6,ink,'s',647)
note(658,'READ THE NUMBERS AS CONDITIONAL','The enclosure depends on the probability and geometry arguments in PC676_Value.md. The direct calculation supports the arithmetic. A separate review of the proof is still needed.',68)
end()


top(7,'06   /   A separate result','How far can switching go?',
'The problem states how to charge for smooth motion and for jumps. There is a further choice about drives that switch infinitely often. A second construction explores that boundary.')
h2(191,'Three different search spaces')
levels=[
('Finite staircases','Any finite list of holds, with exact jump charges.'),
('Bounded variation','All drives with finite total dial travel, including smooth ramps.'),
('Measurable drives','Arbitrary predetermined settings, with the specified extension of work.')]
for i,(a,b) in enumerate(levels):
    y=215+57*i
    rect(52,y,508,49,['#EDF3F1','#E2EFEB','#D6EAE5'][i])
    rect(52,y,4,49,teal)
    txt(66,y+18,a,'b',12.8,navy)
    txt(66,y+36,b,'s',11.4,ink,width=482)
para(52,408,'For another trap, in three dimensions, the proposed proof makes a schedule with infinite total travel cheaper than every bounded-variation schedule. A single particle still experiences only finitely many jumps that change its energy.',508,12.5,16.7,ink,'s',460)
h2(493,'A test hidden in the trap')
para(52,520,'Imagine a program that checks whether a finite list of numbers is allowed. The hard question is whether there is one infinite list whose every beginning passes. The construction places one test after another farther out in the trap.',508,12.4,16.3,ink,'s',568)
para(52,591,'If such a list exists, a special schedule can save work. Conversely, any schedule achieving the required saving reveals a list. Under the stated input assumptions this would rule out any fixed finite stack of converging numerical estimates for the full measurable class.',508,12.4,16.3,ink,'s',645)
note(656,'WHY THE DISTINCTION MATTERS','This second trap permits infinite mean work on some schedules. The finite-cost example on pages 1–3 and its smooth search on page 4 stand on their own.',66)
end()

top(8,'07   /   Review plan','Where to start checking',
'The most useful next step is a skeptical review of the finite-cost argument. It uses the original work rule and can be assessed independently of the harder result about infinite switching.')
h2(191,'Start with the smallest claims')
row(223,'01','Try to beat the time comparison.','In Finite Cost Gap, §§6–8, test whether very close jumps or rapid reversals escape the lower bound. Check the integral identity for the oscillator first.')
row(301,'02','Check the change from two dimensions to one.','In §10 verify that restricting to particles that remain inside a well preserves enough of the likelihood. In §11 check the error estimate after analytic smoothing.')
row(379,'03','Check the revised trap and the number.','Read Matching Bounds, §§1–3, then Value, §§2–4. Challenge the error for particles escaping the wells and the geometric lower bound on mean motion.')
row(457,'04','Review the general results separately.','Check recovery by smooth arcs in Matching Bounds, §§4–5, the budget estimates in Smooth Search, and the infinite-switching argument as a separate claim.')
line(52,531,560,531)
cap(52,555,'WHAT THE CHECKS ESTABLISH')
para(52,579,'The supplied code checks constants, finite examples, the harmonic benchmark and the numerical interval on page 6. It cannot certify the full probability argument or a statement about infinitely many levels.',508,12.3,16.2,ink,'s',623)
rect(52,642,508,83,navy)
txt(66,664,'WORKING PAPER   /   FOR INDEPENDENT REVIEW','b',10.6,'#A7E0D2')
para(66,686,'The proposed proofs await independent review. The original PC-676 question concerns a general prescribed trap. The numerical quartic benchmark covers a separate, much narrower case.',480,11.7,15.2,white,'s',720)
end()
c.save()
