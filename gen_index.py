import json,pathlib
d=json.load(open('items.json'))
order=['全部','水上','空中與太空','軌道','工程機械','農林與雪地','一般與服務車輛']
icon={'水上':'🚢','空中與太空':'✈️','軌道':'🚆','工程機械':'🏗️','農林與雪地':'🌾','一般與服務車輛':'🚚'}
cats=[c for c in order if c=='全部' or any(i['cat']==c for i in d)]
esc=lambda s:s.replace('&','&amp;').replace('<','&lt;')
cards='\n'.join(f'''<a class="card" href="{i['file']}" data-cat="{i['cat']}" data-k="{esc(i['k'])}">
  <span class="thumb"><img loading="lazy" src="thumbs/{i['no']}.jpg" alt="" onerror="this.parentNode.classList.add('noimg')"><span class="cat">{icon.get(i['cat'],'')} {i['cat']}</span></span>
  <span class="body"><span class="type">{esc(i['type_zh'])}</span><span class="model">{esc(i['model'])}</span><span class="foot"><span class="no">#{i['no']}</span><span class="kb">{i['kb']} KB</span></span></span>
</a>''' for i in d)
chips=''.join(f'<button class="chip{" on" if c=="全部" else ""}" data-c="{c}">{icon.get(c,"")} {c}<span class="n">{len(d) if c=="全部" else sum(1 for x in d if x["cat"]==c)}</span></button>' for c in cats)
html=f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>載具 3D 圖鑑 · {len(d)} 台</title>
<style>
:root{{--bg:#080b12;--card:#121826;--card2:#0e131e;--line:#20293a;--fg:#eaf0f8;--dim:#8fa0b8;--acc:#5aa9ff;--acc2:#8b5cf6}}
*{{box-sizing:border-box}}
html{{scroll-behavior:smooth}}
body{{margin:0;background:
  radial-gradient(900px 420px at 12% -10%,rgba(90,169,255,.18),transparent 60%),
  radial-gradient(800px 400px at 92% 0%,rgba(139,92,246,.16),transparent 60%),
  var(--bg);
  color:var(--fg);font-family:-apple-system,"Noto Sans TC","Microsoft JhengHei",sans-serif;-webkit-font-smoothing:antialiased}}
.hero{{max-width:1200px;margin:auto;padding:44px 20px 26px}}
.kicker{{font-size:13px;letter-spacing:.22em;color:var(--acc);text-transform:uppercase;margin-bottom:10px}}
h1{{margin:0;font-size:clamp(26px,5vw,44px);letter-spacing:.02em;line-height:1.2}}
h1 span{{background:linear-gradient(90deg,#7cc4ff,#a78bfa);-webkit-background-clip:text;background-clip:text;color:transparent}}
.sub{{color:var(--dim);font-size:15px;line-height:1.7;margin:12px 0 20px;max-width:640px}}
.stats{{display:flex;gap:10px;flex-wrap:wrap}}
.stat{{padding:9px 14px;border:1px solid var(--line);border-radius:12px;background:rgba(18,24,38,.7);font-size:13px;color:var(--dim)}}
.stat b{{color:var(--fg);font-size:16px;margin-right:4px}}
.tools{{position:sticky;top:0;z-index:9;background:rgba(8,11,18,.86);backdrop-filter:blur(14px);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}}
.tools .in{{max-width:1200px;margin:auto;padding:14px 20px;display:flex;flex-direction:column;gap:12px}}
.searchwrap{{position:relative}}
.searchwrap svg{{position:absolute;left:14px;top:50%;transform:translateY(-50%);width:18px;height:18px;opacity:.55}}
input[type=search]{{width:100%;padding:14px 14px 14px 42px;border-radius:14px;border:1px solid var(--line);background:var(--card);color:var(--fg);font-size:16px;outline:none;transition:.2s}}
input[type=search]:focus{{border-color:var(--acc);box-shadow:0 0 0 3px rgba(90,169,255,.15)}}
.chips{{display:flex;flex-wrap:wrap;gap:8px}}
.chip{{padding:9px 13px;border-radius:999px;border:1px solid var(--line);background:var(--card2);color:var(--fg);font-size:14px;cursor:pointer;min-height:42px;transition:.18s}}
.chip:hover{{border-color:#3a4b6b}}
.chip .n{{margin-left:6px;color:var(--dim);font-size:12px}}
.chip.on{{border-color:var(--acc);color:#cfe6ff;background:linear-gradient(180deg,rgba(90,169,255,.22),rgba(90,169,255,.08))}}
main{{max-width:1200px;margin:auto;padding:20px 20px 70px}}
#cnt{{color:var(--dim);font-size:13px;margin:0 0 14px}}
.grid{{display:grid;gap:16px;grid-template-columns:repeat(auto-fill,minmax(250px,1fr))}}
.card{{display:flex;flex-direction:column;border-radius:16px;overflow:hidden;background:linear-gradient(180deg,var(--card),var(--card2));border:1px solid var(--line);text-decoration:none;color:var(--fg);transition:transform .18s,border-color .18s,box-shadow .18s}}
.card:hover{{transform:translateY(-4px);border-color:#3f6ba8;box-shadow:0 18px 40px -18px rgba(90,169,255,.45)}}
.thumb{{position:relative;display:block;aspect-ratio:4/3;background:linear-gradient(135deg,#16203a,#0c111c);overflow:hidden}}
.thumb img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform .35s}}
.card:hover .thumb img{{transform:scale(1.06)}}
.thumb.noimg img{{display:none}}
.cat{{position:absolute;left:10px;top:10px;padding:4px 9px;border-radius:999px;font-size:11px;background:rgba(6,10,18,.72);border:1px solid rgba(255,255,255,.12);color:#cfe0f5;backdrop-filter:blur(6px)}}
.body{{padding:14px 14px 12px;display:flex;flex-direction:column;gap:4px}}
.type{{font-size:17px;font-weight:700;line-height:1.35}}
.model{{font-size:13px;color:var(--dim);min-height:18px}}
.foot{{display:flex;justify-content:space-between;margin-top:8px;font-size:12px;color:#6f8098}}
.featured{{display:flex;align-items:center;justify-content:space-between;gap:16px;margin:0 0 18px;padding:18px 20px;border-radius:16px;text-decoration:none;color:var(--fg);background:linear-gradient(100deg,rgba(255,60,110,.18),rgba(139,92,246,.16));border:1px solid rgba(255,120,160,.35)}}
.featured:hover{{border-color:#ff7aa2}}
.ftext{{display:flex;flex-direction:column;gap:4px}}
.fk{{font-size:11px;letter-spacing:.18em;color:#ffa3c0}}
.ft{{font-size:18px;font-weight:700}}
.fd{{font-size:13px;color:var(--dim);line-height:1.5}}
.fgo{{font-size:14px;color:#ffb3cb;white-space:nowrap}}
.hide{{display:none}}
.empty{{color:var(--dim);padding:40px 0;text-align:center}}
footer{{color:var(--dim);font-size:13px;padding:0 20px 50px;max-width:1200px;margin:auto;line-height:1.9;border-top:1px solid var(--line);padding-top:24px}}
footer a{{color:var(--acc);text-decoration:none}}
</style>
</head>
<body>
<section class="hero">
  <div class="kicker">3D VEHICLE ATLAS</div>
  <h1>載具 <span>3D 圖鑑</span></h1>
  <div class="sub">共 {len(d)} 台原創虛構載具（虛構品牌／型號／規格，非真實車廠）。點任一台即載入該台互動 3D 圖鑑（單台約 0.8 MB），可離線開啟。</div>
  <div class="stats">
    <div class="stat"><b>{len(d)}</b>台載具</div>
    <div class="stat"><b>{len(cats)-1}</b>大分類</div>
    <div class="stat"><b>單檔</b>離線可用</div>
    <div class="stat"><b>0</b>外部請求</div>
  </div>
</section>
<div class="tools"><div class="in">
  <div class="searchwrap"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>
  <input type="search" id="q" placeholder="搜尋類型或型號：郵輪、推土機、TR-8、Model S…"></div>
  <div class="chips">{chips}</div>
</div></div>
<main>
  <a class="featured" href="https://sulapon.github.io/tesla-model-x-six-seat-showcase/" target="_blank" rel="noopener">
    <span class="ftext"><span class="fk">真實車款 · 另站</span><span class="ft">Tesla Model X 六座 3D 互動圖鑑</span><span class="fd">特斯拉系列（Model X／Y／3／S／Cybertruck 等九車合集）已移到獨立網站 → sulapon.github.io/tesla-model-x-six-seat-showcase</span></span>
    <span class="fgo">前往 →</span>
  </a>
  <p id="cnt"></p>
  <div class="grid" id="g">
{cards}
  </div>
  <div class="empty hide" id="e">沒有符合的載具，換個關鍵字試試</div>
</main>
<footer>
  點卡片進入該載具圖鑑，瀏覽器「上一頁」回到這裡。原始碼：<a href="https://github.com/sulapon/vehicle-3d-showcase">github.com/sulapon/vehicle-3d-showcase</a><br>
  全部為原創虛構載具，由 workbuddy-ai/deepseek-v4.1-flash 子代理生成，經離線 Chrome 實測（0 錯誤、0 外部請求）。特斯拉系列請見上方另站連結。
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
print('bytes',len(html.encode()))
