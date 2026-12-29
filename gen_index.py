import json
d=json.load(open('items.json'))
order=['全部','特斯拉','水上','空中與太空','軌道','工程機械','農林與雪地','一般與服務車輛']
cats=[c for c in order if c=='全部' or any(i['cat']==c for i in d)]
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
cards='\n'.join(f'''<a class="card" href="{i['file']}" data-cat="{i['cat']}" data-k="{esc(i['k'])}">
  <span class="top"><span class="no">{i['no']}</span><span class="kb">{i['kb']} KB</span></span>
  <span class="type">{esc(i['type_zh'])}</span>
  <span class="model">{esc(i['model'])}</span>
  <span class="badge b-{i['cat']}">{i['cat']}</span>
</a>''' for i in d)
chips=''.join(f'<button class="chip{" on" if c=="全部" else ""}" data-c="{c}">{c}<span class="n">{len(d) if c=="全部" else sum(1 for x in d if x["cat"]==c)}</span></button>' for c in cats)
tesla=sum(1 for i in d if i['cat']=='特斯拉')
html=f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>載具 3D 圖鑑 · {len(d)} 台</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#263041;--fg:#e6edf3;--dim:#8b949e;--acc:#58a6ff}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--fg);font-family:-apple-system,"Noto Sans TC","Microsoft JhengHei",sans-serif}}
header{{padding:26px 20px 10px;max-width:1180px;margin:auto}}
h1{{margin:0 0 6px;font-size:clamp(20px,4vw,30px)}}
.sub{{color:var(--dim);font-size:14px;line-height:1.6}}
.tools{{position:sticky;top:0;background:rgba(13,17,23,.95);backdrop-filter:blur(6px);padding:12px 20px;border-bottom:1px solid var(--line);z-index:5}}
.tools .in{{max-width:1180px;margin:auto;display:flex;flex-direction:column;gap:10px}}
input[type=search]{{width:100%;padding:13px 14px;border-radius:10px;border:1px solid var(--line);background:var(--card);color:var(--fg);font-size:16px;outline:none}}
input[type=search]:focus{{border-color:var(--acc)}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}
.chip{{padding:8px 12px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--fg);font-size:14px;cursor:pointer;min-height:40px}}
.chip .n{{margin-left:6px;color:var(--dim);font-size:12px}}
.chip.on{{border-color:var(--acc);color:var(--acc)}}
main{{max-width:1180px;margin:auto;padding:16px 20px 60px}}
#cnt{{color:var(--dim);font-size:13px;margin:0 0 10px}}
.grid{{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(220px,1fr))}}
.card{{display:flex;flex-direction:column;gap:6px;padding:14px;border-radius:12px;background:var(--card);border:1px solid var(--line);text-decoration:none;color:var(--fg);transition:.15s}}
.card:hover{{border-color:var(--acc);transform:translateY(-2px)}}
.top{{display:flex;justify-content:space-between;font-size:12px;color:var(--dim)}}
.no{{letter-spacing:.08em}}
.type{{font-size:18px;font-weight:600;line-height:1.35}}
.model{{font-size:13px;color:var(--dim);flex:1}}
.badge{{align-self:flex-start;padding:3px 9px;border-radius:999px;background:#1f2a3a;color:#9cc3ff;font-size:12px}}
.b-特斯拉{{background:#2a1f2a;color:#ff9ccf}}
.hide{{display:none}}
.empty{{color:var(--dim);padding:30px 0;text-align:center}}
footer{{color:var(--dim);font-size:13px;padding:0 20px 40px;max-width:1180px;margin:auto;line-height:1.7}}
</style>
</head>
<body>
<header>
  <h1>載具 3D 圖鑑</h1>
  <div class="sub">共 {len(d)} 台：原創虛構載具 {len(d)-tesla} 台 ＋ 特斯拉 {tesla} 台。點一台即載入該台 3D 互動圖鑑（單台約 0.8 MB），離線可用。</div>
</header>
<div class="tools"><div class="in">
  <input type="search" id="q" placeholder="搜尋：類型／型號（例：郵輪、推土機、TR-8、Model S）">
  <div class="chips">{chips}</div>
</div></div>
<main>
  <p id="cnt"></p>
  <div class="grid" id="g">
{cards}
  </div>
  <div class="empty hide" id="e">沒有符合的載具，換個關鍵字試試</div>
</main>
<footer>
  使用方式：點卡片進入該載具圖鑑，瀏覽器「上一頁」回到這裡。<br>
  原創虛構載具由 workbuddy-ai/deepseek-v4.1-flash 子代理生成；特斯拉系列為真實車款 3D 圖鑑。
</footer>
<script>
const q=document.getElementById('q'),cards=[...document.querySelectorAll('.card')],chips=[...document.querySelectorAll('.chip')],e=document.getElementById('e'),cnt=document.getElementById('cnt');
let cur='全部';
function apply(){{const s=q.value.trim().toLowerCase();let n=0;
cards.forEach(c=>{{const ok=(cur==='全部'||c.dataset.cat===cur)&&(!s||c.dataset.k.includes(s));c.classList.toggle('hide',!ok);if(ok)n++;}});
e.classList.toggle('hide',n>0);cnt.textContent='顯示 '+n+' / {len(d)} 台';}}
chips.forEach(ch=>ch.addEventListener('click',()=>{{chips.forEach(x=>x.classList.remove('on'));ch.classList.add('on');cur=ch.dataset.c;apply();}}));
q.addEventListener('input',apply);
apply();
</script>
</body>
</html>'''
open('index.html','w',encoding='utf-8').write(html)
print('ok',len(d),'bytes',len(html.encode()))
