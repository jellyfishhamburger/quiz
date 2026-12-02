"""One source for print PDF, editable Word and searchable HTML."""
from pathlib import Path
import sys,json,re,html,shutil,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'courses/idat7215/final'
sys.path.insert(0,str(ROOT.parent/'tmp/print-deps'))
import markdown
from docx import Document
from docx.shared import Pt,Cm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,KeepTogether,PageBreak
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from scipy.cluster.hierarchy import linkage,dendrogram

C=json.loads((OUT/'course.json').read_text(encoding='utf8'))
ASSET=OUT/'figures';ASSET.mkdir(exist_ok=True)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'savefig.facecolor':'white'})
def save(fig,name):
 fig.savefig(ASSET/(name+'.png'),dpi=165,bbox_inches='tight');plt.close(fig)
fig,axes=plt.subplots(1,2,figsize=(7,2.2));t=np.linspace(0,5,160);mean=1-np.exp(-t)
axes[0].plot(t,mean,color='#14675b',label='Repeated trials coincide')
rng=np.random.default_rng(7215)
for i in range(4):axes[1].plot(t,mean+.045*rng.normal(size=len(t)),alpha=.4,lw=.8)
axes[1].plot(t,mean,color='#14675b',lw=2,label='Mean')
for ax,title in zip(axes,['Deterministic','Stochastic']):ax.set(title=title,xlabel='Time',ylabel='Output');ax.legend(fontsize=7,loc='lower right')
fig.tight_layout();save(fig,'deterministic')
fig,ax=plt.subplots(figsize=(7,1.8));ax.set(xlim=(0,10),ylim=(0,2));ax.axis('off')
for cx,label in [(1,'Input\nx = 0.5'),(5,'Hidden\na1 = sigmoid(z1)'),(9,'Output\nz2 (linear)')]:
 ax.plot(cx,1,'o',ms=24,mfc='#edf5f2',mec='#14675b');ax.text(cx,.25,label,ha='center',va='center',fontsize=10)
ax.annotate('',(4.6,1),(1.4,1),arrowprops={'arrowstyle':'->','color':'#14675b','lw':2})
ax.annotate('',(8.6,1),(5.4,1),arrowprops={'arrowstyle':'->','color':'#14675b','lw':2})
ax.text(3,1.5,'w1 = 0.4, b1 = 0.2',ha='center');ax.text(7,1.5,'w2 = 0.6, b2 = 0.1',ha='center');save(fig,'backprop')
fig,axs=plt.subplots(1,2,figsize=(7,2.7));a=axs[0];a.axis('off');a.set(title='Fully connected',xlim=(0,4),ylim=(0,4))
for y in [1,2,3]:
 for z in [.8,1.6,2.4,3.2]:a.plot([1,3],[y,z],color='#9fbdb6',lw=.8)
for x,ys in [(1,[1,2,3]),(3,[.8,1.6,2.4,3.2])]:
 for y in ys:a.plot(x,y,'o',mfc='#edf5f2',mec='#14675b',ms=12)
a=axs[1];a.set(title='Convolution: local + shared',xlim=(-.5,7),ylim=(-.5,5));a.axis('off')
for i in range(6):a.plot([0,5],[i,i],color='#aaa',lw=.6);a.plot([i,i],[0,5],color='#aaa',lw=.6)
from matplotlib.patches import Rectangle
a.add_patch(Rectangle((0,2),2,2,fill=False,ec='#14675b',lw=2));a.add_patch(Rectangle((2,2),2,2,fill=False,ec='#bc7d28',lw=2))
a.annotate('same filter',xy=(3,4.2),xytext=(2.6,5),ha='center',fontsize=9,arrowprops={'arrowstyle':'->'})
fig.tight_layout();save(fig,'fcn-cnn')
dist=np.array([1,2,2,3,2,5,4,3,6,6]);fig,axs=plt.subplots(1,2,figsize=(7,2.8))
for ax,method in zip(axs,['single','complete']):
 dendrogram(linkage(dist,method=method),labels=list('ABCDE'),ax=ax,color_threshold=0,above_threshold_color='#14675b');ax.set(title=method+' linkage',ylabel='Merge distance')
fig.tight_layout();save(fig,'dendrogram')
fig,ax=plt.subplots(figsize=(7,1.8));ax.axis('off')
ax.text(.01,.75,r'$\dot{\mathbf{x}}=A\mathbf{x}+B u,\qquad y=C\mathbf{x}+Du$',fontsize=17)
ax.text(.01,.27,r'$x_1=q,\quad x_2=\dot q\quad\Rightarrow\quad\dot x_1=x_2,\quad\dot x_2=-\frac{k}{m}x_1-\frac{b}{m}x_2+\frac{1}{m}F$',fontsize=15)
save(fig,'state')
fig,ax=plt.subplots(figsize=(7,2));ax.set(xlim=(-16,2),ylim=(-1.5,1.5),xlabel='Real part',ylabel='Imaginary part',title='2025 Q2(b): zeros (o), poles (x)');ax.axhline(0,color='#bbb',lw=.7);ax.axvline(0,color='#bbb',lw=.7)
ax.plot([-8,-14],[0,0],'o',mfc='white',mec='#14675b',ms=9,mew=2);ax.plot([0,-4,-10],[0,0,0],'x',color='#a33f38',ms=9,mew=2)
for x in [-14,-10,-8,-4,0]:ax.annotate(str(x),(x,0),xytext=(0,-18),textcoords='offset points',ha='center')
fig.tight_layout();save(fig,'poles')
fig,ax=plt.subplots(figsize=(6.5,3.4));ax.axis('off')
positions={'S':(4,4),'A':(3,3),'Gr':(5,3),'B':(2,2),'C':(4,2),'Dl':(2,1),'Dm':(3.5,1),'Gc':(5,1),'Gl':(2,0),'Gm':(3.5,0)}
edges=[('S','A'),('S','Gr'),('A','B'),('A','C'),('B','Dl'),('C','Dm'),('C','Gc'),('Dl','Gl'),('Dm','Gm')]
for a,b in edges:
 p,q=positions[a],positions[b];ax.plot([p[0],q[0]],[p[1],q[1]],color='#779b90',zorder=0)
for name,(x,y) in positions.items():ax.scatter(x,y,s=520,facecolor='#edf5f2',edgecolor='#14675b',zorder=1);ax.text(x,y,name[0],ha='center',va='center')
ax.set(xlim=(1,6),ylim=(-.5,4.5));save(fig,'search-tree')
figs={'CT02':'deterministic','CT06':'state','CT08':'poles','DL03':'backprop','DL06':'fcn-cnn','CL03':'dendrogram','P25-4':'search-tree','P25-5':'backprop','P24-5':'dendrogram'}

FONT='C:/Windows/Fonts/msyh.ttc';BOLD='C:/Windows/Fonts/msyhbd.ttc'
pdfmetrics.registerFont(TTFont('YH',FONT,subfontIndex=0));pdfmetrics.registerFont(TTFont('YHB',BOLD,subfontIndex=0))
pdfmetrics.registerFontFamily('YH',normal='YH',bold='YHB',italic='YH',boldItalic='YHB')
S={}
for k,size,lead,col in [('body',9.4,15,'#24332f'),('small',7.7,11.5,'#687670'),('h1',20,28,'#14675b'),('h2',13.8,21,'#14675b'),('h3',11,17,'#24332f'),('table',8.1,12.5,'#24332f')]:
 S[k]=ParagraphStyle(k,fontName='YH',fontSize=size,leading=lead,textColor=colors.HexColor(col),spaceAfter=7,wordWrap='CJK',keepWithNext=k.startswith('h'))
def inline(s):
 s=html.escape(str(s));s=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',s);s=re.sub(r'`(.+?)`',r'<font color="#315d87">\1</font>',s)
 return s
def para(s,k='body'):return Paragraph(inline(s),S[k])
def blocks(md):
 lines=md.strip().splitlines();out=[];i=0
 while i<len(lines):
  if not lines[i].strip():i+=1;continue
  if lines[i].startswith('|'):
   rows=[]
   while i<len(lines) and lines[i].startswith('|'):
    row=[x.strip() for x in lines[i].strip().strip('|').split('|')]
    if not all(re.fullmatch(r'[-: ]+',x) for x in row):rows.append(row)
    i+=1
   out.append(('table',rows));continue
  p=[]
  while i<len(lines) and lines[i].strip() and not lines[i].startswith('|'):p.append(lines[i]);i+=1
  out.append(('p',' '.join(p)))
 return out
def table(rows):
 n=len(rows[0]);widths=[(A4[0]-78)/n]*n
 t=Table([[para(x,'table') for x in row] for row in rows],colWidths=widths,repeatRows=1,hAlign='LEFT')
 t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#edf5f2')),('GRID',(0,0),(-1,-1),.35,colors.HexColor('#cedcd5')),('VALIGN',(0,0),(-1,-1),'TOP'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),5)]));return t
def picture(name):
 from PIL import Image as PImage
 path=ASSET/(name+'.png');w,h=PImage.open(path).size;return Image(str(path),width=480,height=480*h/w)
def footer(c,d):
 c.saveState();c.setFont('YH',7);c.setFillColor(colors.HexColor('#687670'));c.drawString(39,23,'IDAT7215 | 课件与期末卷核对版 | 2026-12-03');c.drawRightString(A4[0]-39,23,str(d.page));c.restoreState()
class Book(SimpleDocTemplate):
 def afterFlowable(self,f):
  if hasattr(f,'bookmark'):
   self.canv.bookmarkPage(f.bookmark);self.canv.addOutlineEntry(f.label,f.bookmark,level=f.level,closed=f.level==0)
def heading(text,id,level):
 p=para(text,'h1' if level==0 else 'h2');p.bookmark=id;p.label=text;p.level=level;return p
def intro(title,question=False):
 a=[para('IDAT7215 · '+title,'h1'),para('Computer Programming for Product Development and Applications','small')]
 a += [para('本册包含50个中英双语答题模板、2025整卷答法及2024/2022重点题与课件补充计算。' if question else '50个主题按实际课件梳理；术语、缩写全称、推导与易混点放在相应概念旁。','body')]
 a += [para(x,'small') for x in C['scope']]
 return a
def pdfbook(question=False):
 story=intro('题目与中英双语解答' if question else '知识点详解',question)
 if question:
  story.append(heading('往年卷与计算题逐步解答','worked',0))
  for w in C['worked']:
   story += [heading(w['title'],w['id'],1),para(w['source'],'small')]
   if w['id'] in figs:story += [picture(figs[w['id']]),Spacer(1,8)]
   for k,x in blocks(w['body']):story.append(table(x) if k=='table' else para(x))
  story.append(PageBreak())
 for m in C['modules']:
  if m['id']!='python':story.append(PageBreak())
  story.append(heading(m['title'],m['id'],0))
  for c in [x for x in (C['questions'] if question else C['cards']) if x['module']==m['id']]:
   story += [heading(c['id']+' '+c['title'],c['id'],1),para(c['source'],'small')]
   if question:
    story += [para('中文参考答案','h3'),para(c['zh']),para('English model answer','h3'),para(c['en']),para('答题覆盖点：'+'；'.join(c['points']),'small')]
   else:
    for k,x in blocks(c['body']):story.append(table(x) if k=='table' else para(x))
    if c['id'] in figs:story += [picture(figs[c['id']]),Spacer(1,8)]
   story.append(Spacer(1,6))
 return story

def doc_inline(p,s):
 for bit in re.split(r'(\*\*.*?\*\*|`.*?`)',s):
  if not bit:continue
  r=p.add_run(bit[2:-2] if bit.startswith('**') else bit[1:-1] if bit.startswith('`') else bit)
  if bit.startswith('**'):r.bold=True
  if bit.startswith('`'):r.font.name='Consolas';r.font.color.rgb=RGBColor.from_string('315D87')
def docbook(question=False):
 doc=Document();sec=doc.sections[0];sec.page_height=Cm(29.7);sec.page_width=Cm(21);sec.top_margin=Cm(1.55);sec.bottom_margin=Cm(1.55);sec.left_margin=Cm(1.65);sec.right_margin=Cm(1.65)
 for sty in ['Normal','Body Text','Heading 1','Heading 2','Heading 3']:
  s=doc.styles[sty];s.font.name='Microsoft YaHei';s._element.rPr.rFonts.set(qn('w:eastAsia'),'微软雅黑')
 normal=doc.styles['Normal'];normal.font.size=Pt(10);normal.paragraph_format.space_after=Pt(6);normal.paragraph_format.line_spacing=1.2
 for st,size in [('Heading 1',19),('Heading 2',14),('Heading 3',11)]:doc.styles[st].font.size=Pt(size);doc.styles[st].font.color.rgb=RGBColor.from_string('14675B')
 doc.add_heading('IDAT7215 · '+('题目与中英双语解答' if question else '知识点详解'),0)
 for x in C['scope']:p=doc.add_paragraph(x);p.style='Caption'
 def md(body):
  for k,x in blocks(body):
   if k=='p':doc_inline(doc.add_paragraph(),x)
   else:
    t=doc.add_table(rows=0,cols=len(x[0]));t.style='Light Shading Accent 1'
    for row in x:
     cells=t.add_row().cells
     for cell,txt in zip(cells,row):doc_inline(cell.paragraphs[0],txt)
    doc.add_paragraph()
 if question:
  doc.add_heading('往年卷与计算题逐步解答',1)
  for w in C['worked']:
   doc.add_heading(w['title'],2);doc.add_paragraph(w['source'],'Caption')
   if w['id'] in figs:doc.add_picture(str(ASSET/(figs[w['id']]+'.png')),width=Cm(16.7))
   md(w['body'])
 for m in C['modules']:
  doc.add_heading(m['title'],1)
  for c in [x for x in (C['questions'] if question else C['cards']) if x['module']==m['id']]:
   doc.add_heading(c['id']+' '+c['title'],2);doc.add_paragraph(c['source'],'Caption')
   if question:
    for lab,txt in [('中文参考答案',c['zh']),('English model answer',c['en'])]:doc.add_heading(lab,3);doc.add_paragraph(txt)
    doc.add_paragraph('答题覆盖点：'+'；'.join(c['points']),'Caption')
   else:
    md(c['body'])
    if c['id'] in figs:doc.add_picture(str(ASSET/(figs[c['id']]+'.png')),width=Cm(16.7))
 foot=sec.footer.paragraphs[0];foot.text='IDAT7215 · 2026-12-03    '
 fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');foot._p.append(fld)
 return doc

css='''body{max-width:900px;margin:30px auto;padding:0 22px;color:#24332f;font:16px/1.85 "Microsoft YaHei",sans-serif}h1,h2,h3{color:#14675b;line-height:1.4}h2{margin-top:2em}small,.source{color:#687670;font-size:13px}table{border-collapse:collapse;width:100%;font-size:14px}th,td{border:1px solid #cedcd5;padding:9px;text-align:left}th{background:#edf5f2}img{display:block;max-width:100%;margin:18px auto}code{background:#eef3f5;padding:2px 5px;overflow-wrap:anywhere}article{margin-bottom:36px}@media print{body{font-size:10pt;margin:0}nav{display:none}h1,h2,h3{break-after:avoid}img,tr{break-inside:avoid}p{orphans:3;widows:3}}'''
def htmlbook(question=False):
 a=['<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>IDAT7215 '+('题目解答' if question else '知识详解')+'</title><style>'+css+'</style><nav><a href="index.html">← 返回期末学习中心</a></nav><h1>IDAT7215 · '+('题目与中英双语解答' if question else '知识点详解')+'</h1>']
 a += ['<p class="source">'+html.escape(x)+'</p>' for x in C['scope']]
 if question:
  a.append('<h2>往年卷与计算题逐步解答</h2>')
  for w in C['worked']:
   a.append('<article id="'+w['id']+'"><h3>'+html.escape(w['title'])+'</h3><p class="source">'+html.escape(w['source'])+'</p>'+markdown.markdown(w['body'],extensions=['tables']))
   if w['id'] in figs:a.append('<img alt="题目示意图" src="figures/'+figs[w['id']]+'.png">')
   a.append('</article>')
 for m in C['modules']:
  a.append('<h2>'+m['title']+'</h2>')
  for c in [x for x in (C['questions'] if question else C['cards']) if x['module']==m['id']]:
   a.append('<article id="'+c['id']+'"><h3>'+c['id']+' '+html.escape(c['title'])+'</h3><p class="source">'+html.escape(c['source'])+'</p>')
   if question:a += ['<h4>中文参考答案</h4><p>'+html.escape(c['zh'])+'</p><h4>English model answer</h4><p>'+html.escape(c['en'])+'</p><p class="source">答题覆盖点：'+html.escape('；'.join(c['points']))+'</p>']
   else:
    a.append(markdown.markdown(c['body'],extensions=['tables']))
    if c['id'] in figs:a.append('<img alt="概念示意图" src="figures/'+figs[c['id']]+'.png">')
   a.append('</article>')
 a.append('</html>');return '\n'.join(a)

for question,stem in [(False,'IDAT7215_Knowledge'),(True,'IDAT7215_Questions')]:
 Book(str(OUT/(stem+'.pdf')),pagesize=A4,leftMargin=39,rightMargin=39,topMargin=37,bottomMargin=40,title='IDAT7215 '+('Questions and Bilingual Answers' if question else 'Knowledge Explained'),author='Study Centre').build(pdfbook(question),onFirstPage=footer,onLaterPages=footer)
 docbook(question).save(OUT/(stem+'.docx'))
 (OUT/('questions.html' if question else 'knowledge.html')).write_text(htmlbook(question),encoding='utf8')

import pymupdf
result=[]
for p in OUT.glob('*.pdf'):
 d=pymupdf.open(p);assert len(d)>5
 text=''.join(page.get_text() for page in d);assert 'IDAT7215' in text
 result.append({'name':p.name,'pages':len(d),'bytes':p.stat().st_size,'text_chars':len(text)})
print(json.dumps(result))
