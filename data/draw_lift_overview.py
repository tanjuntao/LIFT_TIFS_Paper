"""Generate matching editable draw.io and TikZ sources for the LIFT overview."""
from pathlib import Path
import html
import xml.etree.ElementTree as ET

OUT = Path(__file__).resolve().parents[1] / 'figures'
W, H = 1700, 668
C = {'ink':'243447','muted':'536476','border':'C7D0D9','panel':'FAFBFC',
     'blue':'285F9C','bluefill':'EDF4FB','teal':'087F82','tealfill':'E7F3F1',
     'orange':'AA651C','orangefill':'FFF3E1','white':'FFFFFF','gray':'E9EEF2'}
model = ET.Element('mxGraphModel',dx='1700',dy='668',grid='1',gridSize='10',guides='1',tooltips='1',connect='1',arrows='1',fold='1',page='0',pageScale='1',pageWidth=str(W),pageHeight=str(H),math='0',shadow='0',adaptiveColors='auto')
root = ET.SubElement(model,'root');ET.SubElement(root,'mxCell',id='0');ET.SubElement(root,'mxCell',id='1',parent='0')
tex=[]; serial=0

def ident(prefix):
    global serial
    serial+=1
    return f'{prefix}-{serial}'

def geom(cell,x,y,w,h):
    ET.SubElement(cell,'mxGeometry',x=str(x),y=str(y),width=str(w),height=str(h),attrib={'as':'geometry'})

def col(name): return C.get(name,name)

def rect(x,y,w,h,fill='white',stroke='border',radius=8,lw=1.8,name=None):
    name=name or ident('shape')
    sty=f'rounded={int(radius>0)};arcSize=10;absoluteArcSize=1;whiteSpace=wrap;html=1;fillColor=#{col(fill)};strokeColor=#{col(stroke)};strokeWidth={lw};shadow=0;'
    cell=ET.SubElement(root,'mxCell',id=name,value='',style=sty,vertex='1',parent='1');geom(cell,x,y,w,h)
    tex.append(r'\draw[fill='+col(fill)+',draw='+col(stroke)+f',line width={lw}pt,rounded corners={radius}pt] ({x},{y}) rectangle ({x+w},{y+h});')
    return name

def txt(x,y,w,h,label,latex=None,size=26,color='ink',bold=False,align='center',fill=None):
    size=max(size,24)
    name=ident('text');value=label
    sty=f'text;html=1;strokeColor=none;fillColor={"#"+col(fill) if fill else "none"};align={align};verticalAlign=middle;whiteSpace=wrap;rounded=0;fontFamily=Times New Roman;fontSize={size};fontColor=#{col(color)};fontStyle={int(bold)};spacing=0;overflow=visible;'
    cell=ET.SubElement(root,'mxCell',id=name,value=value,style=sty,vertex='1',parent='1');geom(cell,x,y,w,h)
    if latex is None:
        latex=html.unescape(label).replace('<br>','\\\\')
        latex=latex.replace('&',r'\&').replace('_',r'\_')
    anchor={'center':'center','left':'west','right':'east'}[align]
    xx=x+w/2 if align=='center' else (x if align=='left' else x+w)
    opts=f'anchor={anchor},align={align},text width={w}pt,inner sep=0pt,text={col(color)}'
    if fill: opts+=f',fill={col(fill)}'
    weight=r'\bfseries ' if bold else ''
    tex.append(r'\node['+opts+f'] at ({xx},{y+h/2}) {{'+r'\fontsize{'+str(size)+'}{'+str(round(size*1.16,2))+r'}\selectfont '+weight+latex+'};')
    return name

def edge(points,color='ink',width=2.1,dashed=False,arrow=True,jump=False):
    name=ident('edge');sty=f'edgeStyle=none;rounded=0;html=1;strokeColor=#{col(color)};strokeWidth={width};endArrow={"block" if arrow else "none"};endFill=1;endSize=8;startArrow=none;'
    if dashed:sty+='dashed=1;dashPattern=7 5;'
    if jump:sty+='jumpStyle=arc;jumpSize=10;'
    cell=ET.SubElement(root,'mxCell',id=name,value='',style=sty,edge='1',parent='1')
    g=ET.SubElement(cell,'mxGeometry',relative='1',attrib={'as':'geometry'})
    ET.SubElement(g,'mxPoint',x=str(points[0][0]),y=str(points[0][1]),attrib={'as':'sourcePoint'})
    ET.SubElement(g,'mxPoint',x=str(points[-1][0]),y=str(points[-1][1]),attrib={'as':'targetPoint'})
    if len(points)>2:
        a=ET.SubElement(g,'Array',attrib={'as':'points'})
        for x,y in points[1:-1]:ET.SubElement(a,'mxPoint',x=str(x),y=str(y))
    opts=f'draw={col(color)},line width={width}pt,line join=round'
    if dashed:opts+=',dash pattern=on 7pt off 5pt'
    if jump:opts+=',preaction={draw=FFFFFF,line width=7pt}'
    if arrow:opts+=r',-{Stealth[length=9pt,width=7pt]}'
    tex.append(r'\draw['+opts+'] '+' -- '.join(f'({x},{y})' for x,y in points)+';')
    return name

def dot(x,y,color='ink',r=3.5):
    name=ident('junction');cell=ET.SubElement(root,'mxCell',id=name,value='',style=f'ellipse;fillColor=#{col(color)};strokeColor=none;',vertex='1',parent='1');geom(cell,x-r,y-r,r*2,r*2)
    tex.append(r'\fill['+col(color)+f'] ({x},{y}) circle ({r}pt);')

def cells(x,y,n,cellw=25,h=25,fill='bluefill',stroke='blue',highlight=False):
    for k in range(n):rect(x+k*cellw,y,cellw,h,'orangefill' if highlight and k==n-1 else fill,'orange' if highlight and k==n-1 else stroke,0,1.1)

# Stage boundaries and headers.
for x,w,label,proto in [(24,490,'A  Weighted aggregation',r'$\Pi_{\mathsf{Agg}}$'),(550,390,'B  Split selection',r'$\Pi_{\mathsf{BestSplit}}$'),(976,700,'C  Leaf computation',r'$\Pi_{\mathsf{Leaf}}$')]:
    rect(x,140,w,360,'panel','border',10,1.8)
    txt(x+18,148,w-36,42,label,size=30,bold=True,align='left')
    htmlproto={'A':'Π<sub>Agg</sub>','B':'Π<sub>BestSplit</sub>','C':'Π<sub>Leaf</sub>'}[label[0]]
    txt(x+w-130,151,110,34,htmlproto,proto,size=27,color='muted',align='right')

# Reusable input objects.
rect(24,22,370,75,'white','border',7)
txt(38,26,342,29,'Feature bins',size=28,bold=True,align='left')
txt(38,59,342,28,'β (owner) · β̂ (across trees)',r'$\beta$ (owner) $\cdot$ $\hat\beta$ (across trees)',size=25,align='left')
rect(550,22,1126,75,'bluefill','blue',7,2)
txt(572,28,530,30,'Tree-level masked G/H',size=30,bold=True,align='left',color='blue')
txt(572,61,530,25,'Opened once per tree',size=24,color='blue',align='left')
txt(1110,32,42,27,'ĝ',r'$\hat{\mathbf g}$',size=29,color='blue');cells(1162,34,7,32,23)
txt(1110,64,42,27,'ĥ',r'$\hat{\mathbf h}$',size=29,color='blue');cells(1162,66,7,32,23)
txt(1410,40,243,38,'Reused at every depth',size=24,color='blue')

# Main state objects in aggregation.
rect(52,211,192,63,'white','teal',5,1.8)
txt(62,216,172,28,'Apply rule',size=26,bold=True)
txt(62,245,172,22,'at its owner',size=22,color='muted')
txt(54,294,185,28,'Masked path',size=25,bold=True,color='teal')
cells(58,332,5,32,28,'tealfill','teal',True)
txt(54,365,185,30,'ρ̂<sub>d</sub> · append one bit',r'$\hat\rho_d$ $\cdot$ append one bit',size=23,color='teal')
txt(52,413,192,52,'Root: initialize<br>Then: append bit',r'Root: initialize\\Then: append bit',size=22,color='muted')
rect(311,278,178,120,'white','blue',4,1.6)
txt(298,230,205,42,'Histograms',size=27,bold=True)
for xx in [370,429]:edge([(xx,278),(xx,398)],'border',1.1,arrow=False)
for yy in [318,358]:edge([(311,yy),(489,yy)],'border',1.1,arrow=False)
txt(313,281,56,34,'[G]',r'$[G]$',size=24,color='blue');txt(372,281,56,34,'[H]',r'$[H]$',size=24,color='blue');txt(431,281,56,34,'⋯',r'$\cdots$',size=24,color='blue')
for xx in [311,370,429]:
    for yy in [318,358]:txt(xx+3,yy+3,53,34,'⋯',r'$\cdots$',size=25,color='blue')
txt(291,412,214,38,'Right = parent − left',r'Right = parent $-$ left',size=23,color='muted')

# Candidate statistics, score representation, and selector.
rect(574,211,342,55,'bluefill','border',4)
txt(580,214,330,46,'Parent + candidate statistics',r'Parent + candidate statistics',size=24)
rect(574,299,152,61,'white','blue',4)
txt(583,301,134,55,'Residual<br>log scoring',r'Residual\\log scoring',size=25,bold=True)
rect(772,299,144,61,'white','blue',4)
txt(777,301,134,55,'32-bit GC<br>selection',r'32-bit GC\\selection',size=25,bold=True)
rect(574,382,342,57,'orangefill','orange',4,1.6)
txt(582,385,326,50,'Score completion + GC input<br>same exchange',r'Score completion + GC input\\same exchange',size=22,color='orange',bold=True)
txt(747,440,182,28,'rule to its owner',size=23,color='muted')

# Leaf operations and their internal mathematical objects.
for x,w,label in [(1014,160,'Aggregate'),(1252,156,'Solve'),(1484,170,'Local update')]:
    rect(x,240,w,132,'white','blue',5,1.6);txt(x+5,244,w-10,34,label,size=27,bold=True)
# Leaf-statistics glyph.
for xx in [1028,1094]:
    for yy in [287,323]:rect(xx,yy,63,33,'bluefill','border',0,1)
txt(1028,288,63,30,'[G]',r'$[G]$',size=23,color='blue');txt(1094,288,63,30,'[H]',r'$[H]$',size=23,color='blue')
txt(1028,323,63,30,'⋯',r'$\cdots$',size=23,color='blue');txt(1094,323,63,30,'⋯',r'$\cdots$',size=23,color='blue')
# A normalized reciprocal sketch; its axes are schematic, not measurements.
edge([(1272,290),(1272,343),(1388,343)],'muted',1.3,arrow=False)
edge([(1278,294),(1292,310),(1310,322),(1335,330),(1360,335),(1383,338)],'blue',2.2,arrow=False)
txt(1326,279,65,28,'1/c',r'$1/c$',size=23,color='blue');txt(1377,341,25,26,'c',r'$c$',size=22,color='muted')
txt(1228,375,204,30,'v = η nP(c)',r'$v=\eta nP(c)$',size=24,color='blue')
cells(1499,300,5,27,25,'tealfill','teal');txt(1492,334,154,29,'[Δz]',r'$[\Delta\mathbf z]$',size=27,color='teal')
# Retained routing state passes below the solver.
rect(1173,419,307,40,'tealfill','teal',4,1.5)
txt(1179,422,295,33,'Retain [m], [mᴿ], [R]',r'Retain $[m],[m^R],[R]$',size=25,color='teal',bold=True)

# Top-source connections, routed in the inter-panel gutters.
edge([(150,97),(150,121),(16,121),(16,230),(52,230)],'muted',1.8)
txt(158,105,190,28,'β: private rule input',r'$\beta$: private rule input',size=22,color='muted',align='left')
# The fixed masked bin encoding travels down the left boundary to histograms.
edge([(394,60),(508,60),(508,296),(489,296)],'muted',1.8)
txt(444,103,50,27,'β̂',r'$\hat\beta$',size=26,color='muted')
edge([(1100,97),(1100,116),(530,116),(530,338),(489,338)],'blue',2.4)
dot(960,116,'blue')
edge([(960,116),(960,267),(1014,267)],'blue',2.4)
# Partition progression and histogram output.
edge([(148,274),(148,293)],'teal',2)
edge([(218,346),(311,346)],'teal',2.2)
dot(265,346,'teal')
edge([(489,356),(541,356),(541,238),(574,238)],'ink',2.1)
# Score to GC, including the merged handoff.
edge([(650,266),(650,299)],'ink',2.1)
edge([(726,329),(772,329)],'ink',2.1)
txt(733,292,32,27,'[s]',r'$[s]$',size=22)
edge([(749,329),(749,382)],'orange',1.5,dashed=True,arrow=False)
dot(749,329,'orange',3)
# Parent partition is a direct input to leaf aggregation.
edge([(265,346),(265,477),(1044,477),(1044,372)],'teal',2.2,dashed=True)
txt(362,458,372,34,'Final parent partition (retained)',size=23,color='teal',fill='panel')
# Selected final rule and internal-depth feedback.
edge([(916,329),(970,329),(970,211),(1014,211)],'ink',2.1)
txt(1014,195,160,31,'Owner: β → b̂',r'Owner: $\beta\to\hat b$',size=23,color='teal',bold=True)
edge([(1094,226),(1094,240)],'teal',1.8)
dot(930,329,'ink')
txt(920,354,94,32,'d = D−1',r'$d=D-1$',size=20,fill='panel')
edge([(930,329),(930,531),(40,531),(40,242),(52,242)],'ink',2.0,jump=True)
txt(338,514,500,36,'Next internal depth: d < D−1',r'\mbox{Next internal depth: $d<D-1$}',size=25,fill='white')
# Leaf statistics, opening, retained basis, and local reverse update.
edge([(1174,307),(1252,307)],'ink',2.1)
txt(1175,275,76,28,'[G,H]',r'$[G,H]$',size=21)
edge([(1408,307),(1484,307)],'ink',2.1)
txt(1408,275,76,28,'Open v̂',r'Open $\hat v$',size=21,color='orange')
edge([(1144,372),(1144,439),(1173,439)],'teal',2.2,dashed=True)
edge([(1480,439),(1569,439),(1569,372)],'teal',2.2,dashed=True)
# Shared predictions and the next-tree dependency around the outside.
rect(1137,577,292,48,'tealfill','teal',5,1.5)
txt(1142,581,282,39,'Update [z<sup>(t)</sup>]',r'Update $[\mathbf z^{(t)}]$',size=28,color='teal',bold=True)
rect(170,577,205,48,'white','blue',5,1.5)
txt(176,581,193,39,'Derivatives',size=27,bold=True,color='blue')
edge([(1654,307),(1691,307),(1691,601),(1429,601)],'blue',2.2)
edge([(1137,601),(375,601)],'blue',2.2)
txt(490,580,543,40,'Next tree: fresh G/H and path masks',size=26,color='blue',fill='white')
edge([(170,601),(8,601),(8,6),(537,6),(537,59),(550,59)],'blue',2.2)
# Compact semantic legend.
edge([(390,651),(442,651)],'ink',1.9)
txt(452,636,180,28,'data dependency',size=23,color='muted',align='left')
edge([(663,651),(715,651)],'teal',1.9,dashed=True)
txt(726,636,190,28,'retained state',size=23,color='muted',align='left')
txt(1010,636,650,28,'x̂: masked encoding    [x]: secret shares',r'$\hat x$: masked encoding\quad $[x]$: secret shares',size=23,color='muted',align='left')

OUT.mkdir(parents=True,exist_ok=True)
mx=ET.Element('mxfile',host='Electron',agent='LIFT figure generator',version='32.6.10')
diagram=ET.SubElement(mx,'diagram',id='lift-overview',name='LIFT overview');diagram.append(model)
ET.indent(mx,space='  ')
(OUT/'lift_overview.drawio').write_text(ET.tostring(mx,encoding='unicode')+'\n')
colors='\n'.join(r'\definecolor{'+v+'}{HTML}{'+v+'}' for v in sorted(set(C.values())))
head=r'''% Generated by data/draw_lift_overview.py; editable diagram: lift_overview.drawio.
\documentclass[border=7pt]{standalone}
\usepackage{tikz,amsmath,newtxtext,newtxmath}
\usetikzlibrary{arrows.meta}
'''+colors+r'''
\begin{document}
\hyphenpenalty=10000\exhyphenpenalty=10000
\begin{tikzpicture}[x=1pt,y=-1pt]
'''
(OUT/'lift_overview.tex').write_text(head+'\n'.join(tex)+'\n\\end{tikzpicture}\n\\end{document}\n')
print(f'Wrote {len(root)} editable cells and matching TikZ source to {OUT}')
