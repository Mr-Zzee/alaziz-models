#!/usr/bin/env python3
# Apply the new "العزيز" skin (hero, cards, search + counter) on top of the
# existing single-file exam pages, without touching the app bundle.
import sys, io, re, os

SRC = os.environ.get('ALAZIZ_SRC', '/workspace/alaziz-models')
OUT = os.environ.get('ALAZIZ_OUT', '/workspace/new')

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap');
:root{
  --navy:#0E2140; --navy2:#16345F; --navy3:#0A1830;
  --cream:#FBF8F1; --ink:#0B1728; --muted:#5B6B84; --line:#E5E9F0;
  --acc1:__ACC1__; --acc2:__ACC2__; --acc3:__ACC3__;
  --glow:__GLOW__;
}
html,body{background:var(--cream)!important}
body{font-family:Cairo,"Segoe UI",Tahoma,system-ui,sans-serif!important;color:var(--ink)!important;-webkit-font-smoothing:antialiased}
.aziz-main,.aziz-nav-inner{max-width:1180px!important;margin:0 auto!important}
.aziz-page{max-width:none!important;padding:0!important;margin:0!important;background:transparent!important;box-shadow:none!important;border:0!important;border-radius:0!important}
.instinct-file-card{background:transparent!important;border:0!important;box-shadow:none!important;padding:0!important;max-width:none!important}

/* top bar */
.aziz-navbar{background:rgba(251,248,241,.9)!important;border-bottom:1px solid var(--line)!important;position:sticky!important;top:0;z-index:40;backdrop-filter:blur(14px);padding:0!important}
.aziz-nav-inner{padding:12px 22px!important;display:flex!important;align-items:center!important;gap:14px!important}
.aziz-logo{width:44px!important;height:44px!important;border-radius:14px!important;background:linear-gradient(140deg,var(--navy),var(--navy2))!important;color:#fff!important;display:grid!important;place-items:center!important;font-weight:900!important;font-size:1.4rem!important;box-shadow:0 8px 18px rgba(14,33,64,.28)!important}
.aziz-brand-name{font-size:1.02rem!important;font-weight:900!important;color:var(--ink)!important;margin:0!important}
.aziz-brand-sub{font-size:.72rem!important;color:var(--muted)!important;font-weight:600!important;margin:0!important}
.aziz-nav-links{margin-inline-start:auto!important;display:flex!important;gap:6px!important}
.aziz-nav-links a{padding:9px 14px!important;border-radius:999px!important;font-size:.86rem!important;font-weight:700!important;color:var(--muted)!important;background:transparent!important;text-decoration:none!important}
.aziz-nav-links a.is-active{background:var(--navy)!important;color:#fff!important}

/* hero */
.aziz-hero-band{position:relative!important;overflow:hidden!important;color:#fff!important;text-align:center!important;
  padding:64px 22px 78px!important;border-radius:0!important;
  background:radial-gradient(900px 420px at 88% -10%, var(--glow), transparent 62%),
             radial-gradient(700px 380px at 6% 110%, rgba(62,111,168,.42), transparent 60%),
             linear-gradient(135deg,var(--navy3) 0%,var(--navy) 46%,var(--navy2) 100%)!important}
.aziz-pill{display:inline-flex!important;align-items:center!important;gap:8px!important;background:rgba(255,255,255,.10)!important;border:1px solid rgba(255,255,255,.28)!important;color:var(--acc3)!important;padding:7px 16px!important;border-radius:999px!important;font-size:.78rem!important;font-weight:800!important}
.aziz-h1{font-size:0!important;margin:20px 0 16px!important;line-height:1!important}
.aziz-h1 span{display:inline-block!important;font-size:clamp(2.05rem,5.4vw,4.3rem)!important;line-height:1.26!important;font-weight:900!important;letter-spacing:-.5px;padding-bottom:.08em;
  background:linear-gradient(100deg,var(--acc3),var(--acc2) 55%,#fff 92%);-webkit-background-clip:text;background-clip:text;color:transparent!important}
.aziz-lede{max-width:760px!important;margin:0 auto!important;color:#D8E2F1!important;font-size:clamp(.9rem,2vw,1.05rem)!important;line-height:1.95!important;font-weight:600!important}
.aziz-lede b{color:#fff!important}
.aziz-cta{display:inline-flex!important;margin-top:26px!important;background:linear-gradient(135deg,var(--acc3),var(--acc2))!important;color:#2A2000!important;border:0!important;border-radius:14px!important;padding:14px 26px!important;font-weight:800!important;font-size:.95rem!important;text-decoration:none!important;box-shadow:0 14px 30px rgba(0,0,0,.25)!important;transition:transform .18s,box-shadow .18s}
.aziz-cta:hover{transform:translateY(-2px)!important}
.aziz-chips{display:flex!important;gap:10px!important;justify-content:center!important;flex-wrap:wrap!important;margin-top:24px!important}
.aziz-chip{background:rgba(255,255,255,.09)!important;border:1px solid rgba(255,255,255,.16)!important;color:#EAF1FB!important;border-radius:999px!important;padding:8px 16px!important;font-size:.8rem!important;font-weight:700!important}
.aziz-chip b{color:var(--acc3)!important}

/* main */
.aziz-main{padding:0 22px 60px!important}
.aziz-namecard{margin:-36px 0 0!important;background:#fff!important;border:1px solid var(--line)!important;border-radius:22px!important;box-shadow:0 18px 40px rgba(11,23,40,.10)!important;padding:16px 18px!important;position:relative!important;z-index:5!important;display:flex!important;gap:12px!important;align-items:center!important;flex-wrap:wrap!important}
.aziz-namecard label{font-weight:800!important;font-size:.9rem!important;color:var(--navy)!important;margin:0!important}
.aziz-input{flex:1 1 260px!important;background:#F7F5EF!important;border:1px solid var(--line)!important;border-radius:14px!important;padding:12px 14px!important;font-family:inherit!important;font-size:.95rem!important;color:var(--ink)!important;outline:none!important}
.aziz-input:focus{border-color:var(--acc2)!important;box-shadow:0 0 0 3px rgba(0,0,0,.04)!important}
.aziz-hint{margin:0!important;flex-basis:100%!important;font-size:.75rem!important;color:var(--muted)!important;font-weight:600!important}
.aziz-section-head{margin:34px 0 18px!important;display:flex!important;align-items:flex-end!important;justify-content:space-between!important;gap:12px!important}
.aziz-section-head h3{font-size:1.5rem!important;font-weight:900!important;margin:0!important;color:var(--ink)!important}
.aziz-section-head p{margin:6px 0 0!important;color:var(--muted)!important;font-size:.86rem!important;font-weight:600!important}

/* toolbar */
.ax-tools{position:sticky;top:70px;z-index:30;display:flex;gap:12px;align-items:center;flex-wrap:wrap;
  background:rgba(251,248,241,.92);backdrop-filter:blur(10px);padding:12px 0 14px;margin:0 0 6px}
.ax-search{flex:1 1 260px;display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px;box-shadow:0 2px 10px rgba(11,23,40,.06)}
.ax-search svg{opacity:.5;flex:none;color:var(--navy)}
.ax-search input{flex:1;border:0;background:transparent;font-family:inherit;font-size:.95rem;color:var(--ink);outline:none}
.ax-count{font-size:.85rem;font-weight:800;color:var(--navy);background:#F2EFE6;border-radius:12px;padding:11px 16px;white-space:nowrap}
.ax-count b{font-size:1.05rem}
.ax-empty{display:none;text-align:center;padding:50px 20px;color:var(--muted);font-weight:700}
.ax-pending{margin-top:10px;flex-basis:100%;background:#F2EFE6;border:1px dashed #C9D3E2;border-radius:12px;padding:10px 14px;font-size:.82rem;font-weight:800;color:var(--navy)}


/* cards */
.aziz-exam-grid{counter-reset:m!important;display:grid!important;grid-template-columns:repeat(auto-fill,minmax(268px,1fr))!important;gap:22px!important;margin:0!important;padding:0!important}
.aziz-exam-card{position:relative!important;counter-increment:m;display:flex;flex-direction:column;
  background:#fff!important;border:1px solid var(--line)!important;border-radius:22px!important;overflow:hidden!important;
  padding:150px 0 18px!important;margin:0!important;box-shadow:0 2px 10px rgba(11,23,40,.06)!important;
  transition:transform .22s ease,box-shadow .22s ease,border-color .22s ease!important}
.aziz-exam-card:hover{transform:translateY(-7px)!important;box-shadow:0 24px 46px rgba(11,23,40,.15)!important;border-color:#D7DEE9!important}
.aziz-exam-card:before{content:""!important;position:absolute!important;top:0;left:0;right:0;height:150px!important;
  background:linear-gradient(135deg,var(--acc1),var(--acc2) 62%,var(--acc3))!important}
.aziz-exam-card:after{content:attr(data-n)!important;position:absolute!important;top:46px;inset-inline-start:20px!important;
  font-size:3.2rem!important;font-weight:900!important;line-height:1!important;color:#fff!important;opacity:.96!important;
  text-shadow:0 8px 24px rgba(0,0,0,.18)!important;z-index:2!important;font-family:Cairo,sans-serif!important}
.aziz-exam-card>div{padding-inline:18px!important}
.aziz-exam-card>div:first-child{padding-top:0!important}
.aziz-card-top{display:flex!important;align-items:center!important;justify-content:space-between!important;gap:8px!important;margin:0 0 10px!important}
.aziz-badge{position:absolute!important;top:16px;inset-inline-end:18px!important;z-index:2!important;
  background:rgba(255,255,255,.18)!important;border:1px solid rgba(255,255,255,.3)!important;color:#fff!important;
  border-radius:999px!important;padding:5px 12px!important;font-size:.72rem!important;font-weight:800!important;backdrop-filter:blur(4px)}
.aziz-card-count{font-size:.74rem!important;font-weight:800!important;color:var(--muted)!important;background:#F6F4EE!important;border:1px solid var(--line)!important;border-radius:999px!important;padding:6px 11px!important}
.aziz-card-title{position:absolute!important;top:98px;inset-inline-start:18px!important;inset-inline-end:18px!important;z-index:2!important;
  margin:0!important;color:#fff!important;font-size:1rem!important;font-weight:800!important;line-height:1.4!important;text-align:start!important;
  text-shadow:0 2px 10px rgba(0,0,0,.22)!important}
.aziz-card-desc{margin:0!important;font-size:.82rem!important;line-height:1.8!important;color:var(--muted)!important;
  display:-webkit-box!important;-webkit-line-clamp:3!important;-webkit-box-orient:vertical!important;overflow:hidden!important}
.aziz-card-foot{margin-top:auto!important;padding:14px 18px 0!important}
.aziz-card-open{width:100%!important;border:0!important;border-radius:12px!important;padding:12px!important;font-family:inherit!important;
  font-weight:800!important;font-size:.86rem!important;color:#fff!important;cursor:pointer!important;
  background:linear-gradient(135deg,var(--acc1),var(--acc2))!important;box-shadow:0 10px 20px rgba(14,33,64,.18)!important;transition:transform .16s,box-shadow .16s!important}
.aziz-card-open:hover{transform:translateY(-1px)!important;box-shadow:0 14px 26px rgba(14,33,64,.24)!important}

@media(max-width:700px){
  .aziz-nav-inner{padding:10px 16px!important;gap:10px!important}
  .aziz-brand-name{font-size:.92rem!important}
  .aziz-brand-sub{font-size:.68rem!important}
  .aziz-nav-links{display:none!important}
  .aziz-hero-band{padding:44px 16px 64px!important}
  .aziz-lede{font-size:.9rem!important;line-height:1.9!important}
  .aziz-main{padding:0 16px 44px!important}
  .aziz-namecard{margin-top:-28px!important;padding:14px!important;border-radius:18px!important}
  .ax-tools{top:62px}
  .aziz-exam-grid{grid-template-columns:1fr!important;gap:16px!important}
  .aziz-exam-card{padding:140px 0 16px!important}
  .aziz-exam-card:before{height:140px!important}
  .aziz-exam-card:after{top:42px!important;font-size:2.8rem!important}
  .aziz-card-title{top:90px!important}
  .aziz-section-head h3{font-size:1.2rem!important}
}
"""

JS = r"""
(function(){
  var DIG='٠١٢٣٤٥٦٧٨٩';
  function arNum(n){return String(n).replace(/[0-9]/g,function(d){return DIG[+d]});}
  function norm(s){
    return (s||'')
      .replace(/[\u064B-\u0652\u0670\u0640]/g,'')
      .replace(/[أإآٱ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه')
      .replace(/[٠-٩]/g,function(d){return String(DIG.indexOf(d))})
      .replace(/[۰-۹]/g,function(d){return String('۰۱۲۳۴۵۶۷۸۹'.indexOf(d))})
      .replace(/\s+/g,' ').trim().toLowerCase();
  }
  function cards(){return Array.prototype.slice.call(document.querySelectorAll('.aziz-exam-card'));}
  function number(){
    cards().forEach(function(c,i){ if(c.getAttribute('data-n')!==arNum(i+1)) c.setAttribute('data-n',arNum(i+1)); });
  }
  function apply(){
    var inp=document.getElementById('axq'); if(!inp) return;
    var q=norm(inp.value), n=0;
    cards().forEach(function(c){
      var ok = !q || norm(c.textContent).indexOf(q)>=0;
      c.style.display = ok ? '' : 'none';
      if(ok) n++;
    });
    var out=document.getElementById('axn'); if(out) out.textContent=arNum(n);
    var em=document.getElementById('axEmpty'); if(em) em.style.display = (n===0 && q) ? 'block' : 'none';
  }

  /* ---- deep link: ?m=<model number> opens that model ---- */
  var target=(function(){
    try{
      var v=new URLSearchParams(location.search).get('m'); if(!v) return 0;
      var n=parseInt(norm(v).replace(/\D/g,''),10);
      return (n>0)?n:0;
    }catch(e){return 0;}
  })();
  var opened=false, prompted=false;
  function tryOpen(){
    if(!target || opened) return false;
    var list=cards(), c=list[target-1]; if(!c) return false;
    var inp=document.getElementById('studentName');
    var name=inp?String(inp.value||'').trim():'';
    if(name.length>=2){
      var b=c.querySelector('.aziz-card-open');
      if(b){
        b.click(); opened=true;
        var p=document.getElementById('axPending'); if(p) p.parentNode.removeChild(p);
        return true;
      }
    }
    return false;
  }
  function promptName(){
    if(!target || opened || prompted) return;
    var nc=document.querySelector('.aziz-namecard'); if(!nc) return;
    prompted=true;
    try{ nc.scrollIntoView({behavior:'smooth',block:'center'}); }catch(e){ nc.scrollIntoView(); }
    var inp=document.getElementById('studentName');
    if(inp){ setTimeout(function(){ try{ inp.focus({preventScroll:true}); }catch(e){ try{inp.focus();}catch(e2){} } },400); }
    if(!document.getElementById('axPending')){
      var d=document.createElement('div');
      d.id='axPending'; d.className='ax-pending';
      d.textContent='اكتب اسمك، والنموذج هيفتح لوحده.';
      nc.appendChild(d);
    }
  }
  document.addEventListener('input', function(e){
    if(!e.target || e.target.id!=='studentName') return;
    clearTimeout(e.target._axT);
    e.target._axT=setTimeout(function(){ tryOpen(); },900);
  }, true);

  function build(){
    var grid=document.querySelector('.aziz-exam-grid');
    if(!grid) return false;
    if(!document.getElementById('axTools')){
      var d=document.createElement('div');
      d.id='axTools'; d.className='ax-tools';
      d.innerHTML='<div class="ax-search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"></circle><path d="M20.5 20.5L16.7 16.7"></path></svg><input id="axq" type="search" autocomplete="off" placeholder="ابحث باسم النموذج أو رقمه..."></div><div class="ax-count"><b id="axn">'+arNum(cards().length)+'</b> نموذجًا</div>';
      grid.parentNode.insertBefore(d, grid);
      var em=document.createElement('div');
      em.id='axEmpty'; em.className='ax-empty'; em.textContent='مفيش نموذج مطابق للبحث';
      grid.parentNode.insertBefore(em, grid.nextSibling);
      document.getElementById('axq').addEventListener('input', apply);
    }
    number();
    apply();
    if(!tryOpen()) promptName();
    return true;
  }
  function boot(){ build(); }
  if(document.readyState==='loading') document.addEventListener('DOMContentLoaded', boot); else boot();
  var t=null;
  var mo=new MutationObserver(function(){
    if(t) return;
    t=setTimeout(function(){ t=null; number(); if(!document.getElementById('axTools')) build(); else { apply(); if(!tryOpen()) promptName(); } }, 120);
  });
  mo.observe(document.body,{childList:true,subtree:true});
  setTimeout(boot,400); setTimeout(boot,1500);
})();
"""

ACC = {
    'gold':  ('#8C6D22', '#C8A44A', '#E8CD86', 'rgba(200,164,74,.38)'),
    'green': ('#0F4F42', '#1E7D66', '#38A88B', 'rgba(56,168,139,.34)'),
}

def apply_skin(path, out, accent):
    a1, a2, a3, glow = ACC[accent]
    s = io.open(path, encoding='utf-8').read()
    css = CSS.replace('__ACC1__', a1).replace('__ACC2__', a2).replace('__ACC3__', a3).replace('__GLOW__', glow)
    head = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<style id="alaziz-skin">' + css + '</style>\n')
    assert s.count('</head>') == 1
    s = s.replace('</head>', head + '</head>')
    script = '<script id="alaziz-toolbar">' + JS + '</script>\n'
    assert s.count('</body>') == 1
    s = s.replace('</body>', script + '</body>')
    io.open(out, 'w', encoding='utf-8').write(s)
    print('wrote', out, len(s), 'chars', accent)

if __name__ == '__main__':
    apply_skin(SRC+'/arabic.html', OUT+'/arabic.html', 'gold')
    apply_skin(SRC+'/religion.html', OUT+'/religion.html', 'green')
