import sys, pathlib
src = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
h = src.read_text(encoding="utf-8")

css = r"""
<meta name="theme-color" content="#2e9b57">
<style>
@media screen{
 html{scroll-behavior:smooth;scroll-padding-top:100px}
 body{background:#f2f4f7}
 .page{width:auto!important;height:auto!important;max-width:820px;margin:0 auto 14px!important;padding:14px!important;overflow:visible!important;border-radius:16px;box-shadow:0 1px 4px rgba(0,0,0,.06)!important}
 .foot,.namebar{display:none!important}
 .ph{flex-wrap:wrap}.ph .sub{margin-left:0!important;text-align:left!important;width:100%}
 .tw{overflow-x:auto;-webkit-overflow-scrolling:touch;max-width:100%}
 .tw>table{min-width:420px}
 .grid2>*,.grid3>*,.k4>*,.xo>*,.gq>*,.sols>*,.qb,.q{min-width:0}
 .top{position:sticky;top:0;z-index:20;background:#fff;border-bottom:1px solid #d9dee3;box-shadow:0 2px 6px rgba(0,0,0,.05);font-size:16px}
 .top .row{max-width:820px;margin:0 auto;display:flex;align-items:center;gap:10px;padding:8px 16px 4px}
 .top a.home{text-decoration:none;font-weight:700;font-size:14px;color:#1c4c9c;white-space:nowrap}
 .top b{font-size:16px;font-weight:900;flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
 .top nav{max-width:820px;margin:0 auto;display:flex;gap:6px;overflow-x:auto;padding:4px 16px 8px;scrollbar-width:none}
 .top nav::-webkit-scrollbar{display:none}
 .top nav a{flex:none;text-decoration:none;font-size:14px;font-weight:700;padding:3px 12px;border-radius:999px;background:#f1f4f7;color:#333;border:1px solid #dde3e9}
 .toc a{color:inherit;text-decoration:none;display:flex;gap:2.5mm;align-items:center;width:100%}
 details.reveal{margin-top:2mm}
 details.reveal summary{cursor:pointer;font-weight:700;color:#1c4c9c;list-style:none;display:inline-block;padding:.6mm 3mm;border-radius:2mm;background:#e8f0fc;border:1px solid #bcd0f3}
 details.reveal summary::-webkit-details-marker{display:none}
 details.reveal[open] summary{background:#2b6cd4;color:#fff}
 details.reveal .sol{margin-top:2mm;background:#fbfcfd}
 .score{display:flex;gap:2mm;margin-top:2mm}
 .score button{flex:1;padding:1.6mm;border-radius:2mm;border:1.3px solid #d9dee3;background:#fff;font:inherit;font-weight:700;cursor:pointer}
 .score button.on.ok{background:#2e9b57;color:#fff;border-color:#2e9b57}
 .score button.on.ng{background:#d8433b;color:#fff;border-color:#d8433b}
 .result{position:sticky;bottom:10px;margin-top:3mm;background:#3d4a57;color:#fff;border-radius:3mm;padding:2.5mm 3.5mm;font-weight:700;display:flex;justify-content:space-between;align-items:center;box-shadow:0 4px 12px rgba(0,0,0,.2)}
 .result button{background:#fff;color:#3d4a57;border:none;border-radius:2mm;padding:1mm 3mm;font:inherit;font-weight:700;cursor:pointer;white-space:nowrap}
 .dl{display:block;max-width:820px;margin:0 auto 30px;text-align:center;padding:12px;border-radius:12px;background:#fff;border:1.3px solid #d9dee3;text-decoration:none;font-weight:700;color:#1c4c9c}
}
@media screen and (max-width:700px){
 .page{zoom:1.22}
 .grid2,.grid3,.k4,.toc,.xo,.sols,.gq{grid-template-columns:1fr!important}
 .map{grid-template-columns:1fr 1fr!important}
 .opt{grid-template-columns:1fr 1fr!important}.opt.one{grid-template-columns:1fr!important}
 .fig svg{max-height:none!important}
 .grid2>*,.grid3>*,.k4>*,.xo>*,.gq>*,.sols>*,.qb,.q{min-width:0}
 .ctitle h1{font-size:21pt!important}.ctitle{padding:5mm!important}
}
@media print{.top,.dl,details.reveal summary,.score,.result{display:none!important}}
</style>
"""

top = r"""
<header class="top">
 <div class="row"><a class="home" href="../index.html">← 首頁</a><b>營養與運輸 圖解複習</b></div>
 <nav id="topnav"></nav>
</header>
"""

js = r"""
<a class="dl" href="nutrition-transport.pdf">下載 A4 列印版（PDF）</a>
<script>
(function(){
 Study.init({id:'bio-nt',title:'自然 營養與運輸',url:'bio/nutrition-transport.html'});
 var pages=[].slice.call(document.querySelectorAll('section.page:not([data-extra])'));
 pages.forEach(function(p,i){p.id='p'+(i+1);});
 var SEC={p2:'光合作用與葉片',p3:'光合作用實驗',p4:'酵素',p5:'消化系統',p6:'膽汁與小腸吸收',p7:'植物運輸',p8:'蒸散作用',p9:'心臟構造',p10:'肺循環與體循環',p11:'血管與血液',p12:'必考速記與易錯'};
 // nav
 var nav=document.getElementById('topnav');
 [['p2','光合作用'],['p3','光合實驗'],['p4','酵素'],['p5','消化'],['p6','膽汁吸收'],['p7','植物運輸'],['p8','蒸散'],['p9','心臟'],['p10','循環'],['p11','血液'],['p12','易錯'],['cards','字卡'],['p13','快問快答']].forEach(function(n){var a=document.createElement('a');a.href='#'+n[0];a.textContent=n[1];nav.appendChild(a);});
 // toc -> links
 document.querySelectorAll('.toc>div').forEach(function(d){var m=(d.textContent.match(/p\.(\d+)/)||[])[1];if(!m)return;var a=document.createElement('a');a.href='#p'+m;while(d.firstChild)a.appendChild(d.firstChild);d.appendChild(a);});
 // mark buttons on note pages
 Study.markSections(Object.keys(SEC).map(function(id){var s=document.getElementById(id);return {el:s,host:s.querySelector('.ph'),id:id,label:SEC[id]};}));
 // 本節小測驗
 var MINI={
  p2:[['光合作用的產物是？',['二氧化碳和水','葡萄糖和氧氣','澱粉和二氧化碳','氧氣和水蒸氣'],1,'看反應式箭頭的右邊。','二氧化碳＋水 →（光、葉綠體）→ 葡萄糖＋氧氣。'],
      ['葉片中葉綠體最多、光合作用的主要場所是？',['上表皮','柵狀組織','海綿組織','下表皮'],1,'在上表皮下面、排列緊密的細長細胞。','柵狀組織的葉綠體最多；表皮細胞沒有葉綠體。'],
      ['植物在夜晚會進行哪一種作用？',['只有光合作用','只有呼吸作用','兩種都有','兩種都沒有'],1,'光合作用需要光；呼吸作用日夜都在進行。','夜晚沒有光，只進行呼吸作用。']],
  p3:[['實驗中讓葉片脫色，應該怎麼做？',['用熱水直接煮','把葉片放進酒精，隔水加熱','用碘液浸泡','把酒精直接放在火上加熱'],1,'葉綠素溶在酒精裡；酒精易燃。','酒精隔水加熱：溶出葉綠素，又避免酒精起火。'],
      ['葉片「遮光」的部分滴碘液後呈現？',['藍黑色','黃褐色','綠色','磚紅色'],1,'遮光的地方能不能產生澱粉？','沒有澱粉，所以是碘液本身的黃褐色。'],
      ['BTB 溶液由藍色變成黃色，表示水中？',['二氧化碳增加','二氧化碳減少','氧氣增加','澱粉增加'],0,'BTB 遇酸變黃；二氧化碳溶於水呈酸性。','吹氣或呼吸作用增加二氧化碳，BTB 就變黃。']],
  p4:[['唾液澱粉酶作用最好的溫度約是？',['0°C','20°C','37°C','100°C'],2,'和人的體溫差不多。','最適溫度約 37°C；100°C 會破壞酵素。'],
      ['胃蛋白酶適合在哪一種環境作用？',['強酸性','中性','弱鹼性','強鹼性'],0,'胃液裡有鹽酸。','胃蛋白酶的最適 pH 約為 2（強酸性）。'],
      ['人類不能分解纖維素，與酵素的哪一種特性有關？',['可以重複使用','專一性','受溫度影響','受酸鹼影響'],1,'一種酵素只能作用在特定物質上。','人類沒有分解纖維素的酵素，這是專一性。']],
  p5:[['下列哪一個<b>不是</b>食物經過的消化道？',['食道','胃','胰臟','大腸'],2,'消化腺分泌消化液，但食物不經過。','胰臟是消化腺，分泌胰液到小腸。'],
      ['消化與吸收的主要場所是？',['胃','小腸','大腸','食道'],1,'最長、有很多絨毛的器官。','小腸是消化和吸收的主要場所；大腸主要吸收水分。'],
      ['含有分解醣類、蛋白質、脂質三種酵素的消化液是？',['唾液','胃液','膽汁','胰液'],3,'它從胰臟分泌，流進小腸。','胰液的酵素種類最多；膽汁不含酵素。']],
  p6:[['膽汁由哪個器官製造？',['膽囊','肝臟','胰臟','小腸'],1,'膽囊只負責儲存。','肝臟製造 → 膽囊儲存 → 膽管送到小腸。'],
      ['蛋白質最後被分解成？',['葡萄糖','胺基酸','脂肪酸','甘油'],1,'澱粉→葡萄糖；脂質→脂肪酸＋甘油；那蛋白質呢？','蛋白質的最終產物是胺基酸。'],
      ['脂肪酸和甘油主要由小腸絨毛中的哪裡吸收？',['微血管','乳糜管','導管','篩管'],1,'絨毛中央那條管子。','葡萄糖、胺基酸進微血管；脂肪酸、甘油進乳糜管。']],
  p7:[['運送水和礦物質的是？',['韌皮部','木質部','形成層','表皮'],1,'紅墨水實驗中被染紅的部分。','木質部運水和礦物質，由下往上。'],
      ['環狀剝皮後切口上方膨大，是因為哪個構造被切斷？',['木質部','韌皮部','髓','氣孔'],1,'剝掉的是樹皮；膨大是養分堆積。','韌皮部在樹皮中，被切斷後養分無法往下運送。'],
      ['下列哪一種植物的維管束是散生、沒有形成層？',['向日葵','玉米','榕樹','番茄'],1,'散生是單子葉植物的特徵。','玉米是單子葉植物。']],
  p8:[['蒸散作用主要經由哪裡散失水分？',['根毛','氣孔','導管','篩管'],1,'水蒸氣從葉片的開口散出。','蒸散主要經由氣孔。'],
      ['下列哪一個條件會使蒸散作用變快？',['空氣潮濕','沒有風','光照強','夜晚'],2,'晴朗、高溫、乾燥、有風，蒸散都會變快。','光照強時氣孔張開，蒸散變快。'],
      ['量筒實驗在水面加一層油，目的是？',['提供植物養分','防止水面直接蒸發','增加水的重量','殺菌'],1,'要讓量筒減少的水，只代表植物散失的水。','油層防止水直接從水面蒸發。']],
  p9:[['心臟四個腔室中，壁最厚的是？',['右心房','右心室','左心房','左心室'],3,'要把血送到全身，需要最大的力量。','左心室心肌最厚。'],
      ['心房連接的是哪一種血管？',['動脈','靜脈','微血管','淋巴管'],1,'口訣：「房進室出」。','心房接靜脈（血流進來），心室接動脈（血流出去）。'],
      ['心臟中瓣膜的功能是？',['製造血球','防止血液逆流','交換氣體','過濾廢物'],1,'它讓血液只能往一個方向流。','瓣膜防止血液逆流。']],
  p10:[['肺循環從哪一個腔室開始？',['左心室','右心室','左心房','右心房'],1,'肺循環把缺氧血送到肺。','右心室 → 肺動脈 → 肺 → 肺靜脈 → 左心房。'],
      ['主動脈中流的是？',['缺氧血','充氧血','淋巴','組織液'],1,'主動脈從左心室出發。','主動脈把充氧血送到全身。'],
      ['體循環的血液最後流回哪一個腔室？',['右心房','左心房','右心室','左心室'],0,'全身用過的血經上、下大靜脈回心臟。','體循環終點是右心房。']],
  p11:[['血液和組織細胞在哪一種血管交換物質？',['動脈','靜脈','微血管','主動脈'],2,'管壁只有一層細胞的血管。','微血管是物質交換的場所。'],
      ['含有血紅素、負責運送氧氣的是？',['白血球','紅血球','血小板','血漿'],1,'數量最多、雙凹圓盤狀的血球。','紅血球含血紅素，運送氧氣。'],
      ['四肢靜脈中防止血液逆流的構造是？',['瓣膜','心肌','微血管','血小板'],0,'心臟裡也有同樣功能的構造。','靜脈瓣膜防止血液逆流。']]
 };
 Object.keys(MINI).forEach(function(id){Study.mini(document.getElementById(id),null,SEC[id],MINI[id]);});
 // quiz: answers + which note each question belongs to
 var ANS='CADBCABCADBDCDABCBDACBDCABACDA';
 var MAP={1:'p3',2:'p3',3:'p3',4:'p3',5:'p4',6:'p4',7:'p4',8:'p6',9:'p6',10:'p6',11:'p7',12:'p7',13:'p7',14:'p8',15:'p8',16:'p8',17:'p9',18:'p10',19:'p11',20:'p11',21:'p3',22:'p4',23:'p6',24:'p9',25:'p8',26:'p10',27:'p10',28:'p8',29:'p6',30:'p3'};
 var qmap={};document.querySelectorAll('.q>.qn').forEach(function(n){qmap[n.textContent.trim()]=n.parentNode;});
 var lastQ=null;
 document.querySelectorAll('.sol').forEach(function(s){
   var m=(s.querySelector('h3').textContent.match(/第\s*(\d+)\s*題/)||[])[1];var q=qmap[m];if(!q)return;
   var qb=q.querySelector('.qb')||q, ol=qb.querySelector('ol.opt');if(!ol)return;
   var opts=[].map.call(ol.querySelectorAll('li'),function(li){return li.innerHTML.replace(/^\s*\([A-D]\)\s*/,'');});
   ol.parentNode.removeChild(ol);
   var y=s.querySelector('.y'),n=s.querySelector('.n');
   var stem=qb.querySelector('p').cloneNode(true);[].forEach.call(stem.querySelectorAll('.qtag'),function(t){t.remove();});
   var why={};
   if(n){var re=/<b>✗\s*([^<]*)<\/b>([\s\S]*?)(?=<b>✗|$)/g,mm;
     while((mm=re.exec(n.innerHTML))){var txt=mm[2].trim(),idx=[];
       (mm[1].match(/\(([A-D])\)/g)||[]).forEach(function(x){idx.push('ABCD'.indexOf(x.charAt(1)));});
       if(!idx.length){var k='甲乙丙丁'.indexOf(mm[1].trim().charAt(0));if(k>=0)idx.push(k);}
       idx.forEach(function(k){why[k]=txt;});}}
   Study.attach(qb,{id:m,q:stem.innerHTML,opts:opts,ans:'ABCD'.indexOf(ANS[m-1]),sec:MAP[m],secName:SEC[MAP[m]],why:why,
     hint:'回到「'+SEC[MAP[m]]+'」那一段，再看一次圖和重點。',explain:(y?'<p>'+y.innerHTML+'</p>':'')+(n?'<p class="n">'+n.innerHTML+'</p>':''),
     fig:!!(q.closest('.gq')||qb.querySelector('table'))});
   lastQ=q;
 });
 // drop answer pages
 pages.forEach(function(p){if(p.querySelector('.sols,.akey'))p.parentNode.removeChild(p);});
 document.querySelectorAll('.toc a').forEach(function(a){if(!document.querySelector(a.getAttribute('href'))){a.href='#p13';var pg=a.querySelector('.pg');if(pg)pg.textContent='答錯會顯示';}});
 if(lastQ)Study.summary(lastQ.closest('section'));
 // wrap tables
 document.querySelectorAll('table').forEach(function(t){if(t.closest('.tw'))return;var w=document.createElement('div');w.className='tw';t.parentNode.insertBefore(w,t);w.appendChild(t);});
 // flashcards
 Study.cards(document.getElementById('fc'),{id:'bio-nt',aLabel:'名詞',bLabel:'意思',cards:[
  ['葉綠體','進行光合作用的構造，含葉綠素'],['氣孔','兩個保衛細胞圍成的開口；氣體進出、水蒸氣散失'],['保衛細胞','控制氣孔開閉；吸水膨脹時氣孔打開，含葉綠體'],
  ['柵狀組織','排列緊密、葉綠體最多，光合作用主要場所'],['海綿組織','排列疏鬆、空隙多，利於氣體流通'],
  ['酵素','大多由蛋白質構成的生物催化劑，可重複使用'],['專一性','一種酵素只作用於特定物質'],['碘液','檢驗澱粉，有澱粉變藍黑色'],['本氏液','檢驗葡萄糖、麥芽糖，需隔水加熱，變黃／橙／磚紅'],
  ['膽汁','肝臟製造、膽囊儲存；不含酵素，乳化脂肪'],['乳化','把大脂肪球打散成小脂肪滴，增加表面積（物理性消化）'],['小腸絨毛','增加吸收的表面積'],['乳糜管','絨毛中央的管子，吸收脂肪酸和甘油'],
  ['木質部','運送水和礦物質，由下往上'],['韌皮部','運送養分（醣類），上下雙向'],['形成層','雙子葉植物莖中，使莖長粗'],['蒸散作用','水以水蒸氣從氣孔散失；產生拉力、降低葉溫'],
  ['肺循環','右心室 → 肺動脈 → 肺 → 肺靜脈 → 左心房'],['體循環','左心室 → 主動脈 → 全身 → 大靜脈 → 右心房'],['肺動脈','從右心室送缺氧血到肺'],['肺靜脈','把充氧血從肺送回左心房'],
  ['紅血球','無細胞核、數量最多，含血紅素運送氧氣'],['白血球','有細胞核、數量最少，吞噬病原體'],['血小板','細胞碎片、最小，幫助凝血'],['微血管','管壁只有一層細胞，物質交換的場所']
 ]});
})();
</script>
"""

h = h.replace('<meta name="viewport"', '<meta name="viewport"', 1)
h = h.replace('</head>', css + '<link rel="stylesheet" href="../assets/study.css?v=20261204d">\n</head>', 1)
fc = r"""
<section class="page" data-extra id="cards" style="--c:var(--b)">
  <div class="ph"><div class="num">卡</div><h1>名詞字卡</h1><div class="sub">點卡片翻面；按「會了」或「還不熟」<br>可以只重刷還不熟的卡片</div></div>
  <div id="fc"></div>
</section>
"""
marker = '<!-- ================= P13 QUIZ 1 ================= -->'
assert marker in h
h = h.replace(marker, fc + marker, 1)
js = js.replace('<script>\n(function(){', '<script src="../assets/study.js?v=20261204d"></script>\n<script>\n(function(){', 1)
h = h.replace('<body>\n', '<body>\n' + top, 1)
h = h.replace('<title>營養與運輸複習講義</title>', '<title>營養與運輸｜圖解複習</title>', 1)
i = h.rfind('</body>')
h = h[:i] + js + h[i:]
# cover: remove print-oriented usage tip page refs stay valid as links
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(h, encoding="utf-8")
print("ok", len(h))
