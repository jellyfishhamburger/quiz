from pathlib import Path
import re,json,hashlib
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'courses/idat7215/final'
p=OUT/'app.js';s=p.read_text(encoding='utf8').replace('48','50')
s=s.replace("'P25-5':'backprop',","'P25-4':'search-tree','P25-5':'backprop',")
# A full practice attempt must be possible without locating a separate local PDF.
s=s.replace("${esc(mockPrompts[id])}</p><textarea", "${esc(mockPrompts[id])}</p>${mockMaterial(id)}<textarea")
insert=r'''
function mockMaterial(id){
if(id==='P25-1')return '<pre><code>(i) my_tuple=(10,20,30,40,50)\nprint(my_tuple[2])\n\n(ii) a=np.arange(10)\nprint(a*2)\n\n(iii) a=np.arange(9).reshape(3,3)\nrow=np.array([0,1]); col=np.array([1,2])\nprint(a[row,col])\n\n(iv) a=np.array([[5,6,8,6],[4,6,9,1],[2,6,1,9]])\nprint(a.sum(axis=1))\n\n(v) a=[1,6,3,9,7,8]\na.sort(reverse=True)\nprint(a[5:2:-2])</code></pre>';
if(id==='P25-4')return '<img src="figures/search-tree.png" alt="2025原卷树结构重绘：S分支为A和G，A下为B和C"><p class="help">按从左到右完整遍历，同名标签视为不同节点。</p>';
if(id==='P25-5')return fig(id);
return '';
}
'''
if 'function mockMaterial(' not in s:s=s.replace('function setClock(){',insert+'\nfunction setClock(){')
s=s.replace('完整代码可参考自己电脑中的2025原卷第2页。','代码如下，np表示NumPy。')
# Explicit navigation avoids a hashchange/timer race losing the module filter.
s=s.replace("if(link){filter={query:'',module:link.dataset.module,weak:false,fav:false};if(location.hash==='#knowledge'){ev.preventDefault();render();}return;}","if(link){ev.preventDefault();filter={query:'',module:link.dataset.module,weak:false,fav:false};history.replaceState(null,'','#knowledge');render();return;}")
s=s.replace("root.addEventListener('click',ev=>{const a=ev.target.closest('[data-module]');if(a){const mod=a.dataset.module;setTimeout(()=>{filter.module=mod;render();},0);}});",'')
p.write_text(s,encoding='utf8')
# Existing course content and localStorage keys are kept unchanged.
import subprocess
p=ROOT/'index.html';original=subprocess.check_output(['git','show','HEAD:index.html'],cwd=ROOT);s=original.decode('utf8')
pattern=r'<a class="card" href="courses/idat7215/(?:index\.html|final/index\.html)">.*?</a>'
new='''<a class="card" href="courses/idat7215/final/index.html"><div class="top"><span class="dot"></span><span class="code">IDAT7215</span><span class="badge">期末复习 · 已更新</span></div><div class="name">Computer Programming for Product Development and Applications</div><div class="desc">50个课件知识主题、50个中英双语简答模板、14组真题与计算详解。补齐控制系统与深度学习，可下载知识详解和题目解答，支持五选四计时自测。</div><div class="meta"><span>课件 + 2022/2024/2025期末卷</span><span>知识详解 / 双语简答 / 真题计算</span></div></a>'''
s,count=re.subn(pattern,lambda _:new,s,count=1,flags=re.S)
assert count==1
s=s.replace('每门课一个独立页面：讲义精讲 + 真题速记 + 模拟题（带答案解析）。手机也能直接打开。','按课件读懂知识点，用真题练习与复盘。支持下载复习资料，手机也能直接打开。')
p.write_bytes(s.encode('utf8'))
p=ROOT/'courses/idat7215/index.html';original=subprocess.check_output(['git','show','HEAD:courses/idat7215/index.html'],cwd=ROOT);s=original.decode('utf8')
if 'idat7215-final-banner' not in s:
 banner='<aside id="idat7215-final-banner" style="padding:15px 20px;background:#e9f2e9;color:#213a34;border-bottom:1px solid #d9e1d9"><b>期末复习已更新：</b>包含新增控制系统、深度学习和五选四真题。<a href="final/index.html" style="color:#14675b;font-weight:bold">进入期末学习中心 →</a><br><small>当前页面保留原期中内容和进度；这里的旧考试日期、时长与Week 6范围不适用于本次期末。</small></aside>'
 s,n=re.subn(r'(<body[^>]*>)',lambda m:m[1]+banner,s,count=1);assert n==1
 p.write_bytes(s.encode('utf8'))
audit=[]
sources=ROOT.parent/'tmp/7215/sources.json'
if sources.exists():
 for name,d in json.loads(sources.read_text(encoding='utf8')).items():
  path=Path(d['path'])
  audit.append({'filename':name,'pages':len(d['pages']),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'type':d['folder']})
 (OUT/'sources.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2),encoding='utf8')
print('Integrated final entry; preserved prior course content and progress keys.')
