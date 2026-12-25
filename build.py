import pathlib, re, base64
root=pathlib.Path(__file__).parent
def datauri(rel,mime):
    return "data:"+mime+";base64,"+base64.b64encode((root/rel).read_bytes()).decode()
LOGO_INK=datauri("img/logo-ink.png","image/png")
LOGO_OS=datauri("img/logo-opensea.svg","image/svg+xml")
LOGO_HK=datauri("img/logo-hookit.png","image/png")
v3=(root.parent/'cinenote-mockup'/'v3-3d.html').read_text()
# extract style + scene script
style=re.search(r'<style>(.*?)</style>',v3,re.S).group(1)
scene=re.search(r'<script>\n(window\.onerror.*?)</script>',v3,re.S).group(1)
scene='\n'.join(scene.split('\n')[3:]).replace('Math.min(window.devicePixelRatio||1,2)','Math.min(window.devicePixelRatio||1,1.5)').replace('key.shadow.mapSize.set(2048,2048)','key.shadow.mapSize.set(1024,1024)').replace('$C'+'NOTE','$CINE')
extra_css="""
nav .links{display:none;gap:18px;font-size:12px;letter-spacing:.14em;font-weight:700}
nav .links a{color:var(--mut);text-decoration:none}nav .links a:hover{color:#fff}
@media(min-width:860px){nav .links{display:flex}}
section.blk{max-width:1280px;margin:0 auto;padding:44px 20px 8px}
.k2{font-size:10px;letter-spacing:.28em;font-weight:800;color:#a5f3fc;margin-bottom:12px}
h2.big{font-size:clamp(30px,6vw,54px);line-height:1.05;font-weight:850;letter-spacing:-.01em}
.lead{color:#d9d2ff;line-height:1.7;max-width:760px;margin-top:14px;font-size:16px}
.grid{display:grid;gap:14px;margin-top:26px}
@media(min-width:760px){.grid.c3{grid-template-columns:repeat(3,1fr)}.grid.c2{grid-template-columns:repeat(2,1fr)}}
.panel{border:1px solid rgba(167,139,250,.35);background:linear-gradient(160deg,rgba(76,29,149,.35),rgba(10,6,24,.6));border-radius:20px;padding:22px}
.panel h3{font-size:15px;letter-spacing:.08em;margin-bottom:10px}
.panel p{color:var(--mut);line-height:1.65;font-size:14px}
.panel .num{font-size:34px;font-weight:850;background:linear-gradient(92deg,var(--lav),var(--cyan),var(--magenta));-webkit-background-clip:text;background-clip:text;color:transparent}
table{width:100%;border-collapse:collapse;margin-top:22px;font-size:14px}
th,td{padding:13px 12px;border-bottom:1px solid rgba(167,139,250,.25);text-align:left}
th{letter-spacing:.14em;font-size:11px;color:#a5f3fc}
td{color:#e6e0ff}
.timeline{display:grid;gap:0;margin-top:26px}
.tl{display:flex;gap:16px;padding:18px 0;border-bottom:1px solid rgba(167,139,250,.22)}
.tl .t{font-weight:850;color:var(--cyan);min-width:92px;font-size:13px;letter-spacing:.06em}
.tl p{color:var(--mut);line-height:1.6;font-size:14px}.tl b{color:#fff}
.faq details{border:1px solid rgba(167,139,250,.3);border-radius:16px;padding:16px 18px;margin-top:12px;background:rgba(76,29,149,.18)}
.faq summary{cursor:pointer;font-weight:800}
.faq p{color:var(--mut);line-height:1.65;margin-top:10px;font-size:14px}
footer.site{max-width:1280px;margin:60px auto 0;padding:34px 20px 110px;border-top:1px solid rgba(167,139,250,.25);display:grid;gap:26px}
@media(min-width:760px){footer.site{grid-template-columns:2fr 1fr 1fr 1fr;padding-bottom:44px}}
footer.site h4{font-size:11px;letter-spacing:.24em;color:#a5f3fc;margin-bottom:12px}
footer.site a{display:block;color:var(--mut);text-decoration:none;padding:5px 0;font-size:14px}
footer.site p{color:var(--mut);line-height:1.65;font-size:14px;max-width:340px}
.tabbar{position:fixed;left:12px;right:12px;bottom:12px;z-index:50;display:flex;justify-content:space-around;background:rgba(16,8,40,.88);backdrop-filter:blur(14px);border:1px solid rgba(167,139,250,.4);border-radius:999px;padding:10px 6px}
.tabbar a{color:var(--mut);text-decoration:none;font-size:11px;font-weight:800;letter-spacing:.08em;padding:6px 10px;border-radius:999px}
.tabbar a.on{color:#0a0618;background:linear-gradient(92deg,var(--cyan),var(--magenta))}
@media(min-width:860px){.tabbar{display:none}}
input.wallet{flex:1;min-width:0}
.note.err{border-color:rgba(248,113,113,.6)}
.note.hide{display:none}
.doc{max-width:820px;margin:0 auto;padding:34px 20px 20px}
.doc h1{font-size:clamp(34px,7vw,58px)}
.doc h2{margin:34px 0 10px;font-size:20px}
.doc p,.doc li{color:#d9d2ff;line-height:1.75;font-size:15px}
.doc ul{padding-left:20px;margin-top:8px}
code{background:rgba(124,58,237,.25);padding:2px 7px;border-radius:6px;font-size:13px;word-break:break-all}
.follow{display:block;width:100%;margin-top:16px;border:1px solid rgba(165,243,252,.55);border-radius:16px;padding:17px;font-size:16px;font-weight:850;color:#fff;text-align:center;text-decoration:none;background:rgba(8,145,178,.22);box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}
.follow:active{transform:scale(.99)}
.share:disabled{opacity:.45;cursor:not-allowed;box-shadow:none}
.gate{margin-top:10px;color:var(--mut);font-size:13px;line-height:1.5;text-align:center}
.gate b{color:#a5f3fc}

.platforms{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:26px}
.plat{border:1px solid rgba(167,139,250,.35);border-radius:20px;padding:22px 12px;text-align:center;background:linear-gradient(165deg,rgba(76,29,149,.38),rgba(10,6,24,.65));transition:transform .25s ease,border-color .25s ease}
.plat:hover{transform:translateY(-3px);border-color:rgba(165,243,252,.7)}
.plat img{width:52px;height:52px;object-fit:contain;border-radius:14px;display:block;margin:0 auto 12px}
.plat h3{font-size:13px;letter-spacing:.16em}
.plat p{color:var(--mut);font-size:12px;line-height:1.55;margin-top:6px}
.plat a{color:#a5f3fc;text-decoration:none;font-size:12px;font-weight:800;letter-spacing:.06em}
@media(max-width:520px){.plat{padding:16px 6px}.plat img{width:40px;height:40px}.plat p{display:none}}
section.blk{scroll-margin-top:80px}
.panel,.plat{box-shadow:inset 0 1px 0 rgba(255,255,255,.08),0 18px 40px rgba(0,0,0,.28)}
.steps{grid-template-columns:repeat(2,1fr)}
/* FILM CARD SYSTEM v4: ticket stubs, sprocket holes, marquee bulbs, credits */
.plat,.panel,.step,.faq details,.card{position:relative;overflow:hidden}
.plat::before,.panel::before{content:"";position:absolute;left:0;right:0;top:0;height:14px;background-image:radial-gradient(circle at 8px 7px,rgba(10,6,24,.95) 3.2px,transparent 3.6px);background-size:22px 14px;background-repeat:repeat-x;opacity:.9}
.plat::after,.panel::after{content:"";position:absolute;left:14px;right:14px;bottom:34px;border-top:2px dashed rgba(196,181,253,.45)}
.plat{padding:34px 10px 46px;border-radius:6px 6px 18px 18px;background:linear-gradient(180deg,rgba(124,58,237,.5),rgba(19,10,43,.92) 55%);clip-path:polygon(0 0,100% 0,100% calc(100% - 14px),calc(100% - 14px) 100%,14px 100%,0 calc(100% - 14px))}
.plat img{background:#fff;padding:6px;border-radius:16px;box-shadow:0 10px 26px rgba(0,0,0,.45),0 0 0 1px rgba(255,255,255,.25)}
.plat h3{font-family:Georgia,serif;font-size:15px;letter-spacing:.22em}
.plat a{position:absolute;left:0;right:0;bottom:12px}
.panel{border-radius:6px;padding:36px 22px 48px;background:linear-gradient(180deg,rgba(88,28,135,.42),rgba(12,7,28,.88))}
.panel .num{font-family:Georgia,serif;font-style:italic}
.panel h3{letter-spacing:.24em;color:#fde68a}
.step{border-radius:4px;background:repeating-linear-gradient(180deg,rgba(76,29,149,.34) 0 26px,rgba(30,16,64,.5) 26px 27px);border-left:3px solid var(--cyan)}
.step b{font-family:Georgia,serif;letter-spacing:.06em}
.card{border-radius:10px;box-shadow:0 0 0 1px rgba(167,139,250,.4),0 24px 60px rgba(0,0,0,.5)}
.card::before{content:"";position:absolute;top:0;left:18px;right:18px;height:10px;background-image:radial-gradient(circle, #fde68a 2.6px, rgba(253,230,138,.25) 4px, transparent 5px);background-size:26px 10px;background-repeat:repeat-x;filter:drop-shadow(0 0 6px rgba(253,230,138,.8))}
.tl{position:relative;padding-left:26px}
.tl::before{content:"";position:absolute;left:6px;top:22px;width:9px;height:9px;border-radius:50%;background:var(--cyan);box-shadow:0 0 12px var(--cyan)}
.tl .t{font-family:Georgia,serif;font-style:italic;color:#fde68a}
table{border:1px solid rgba(167,139,250,.35);border-radius:8px;overflow:hidden}
th{background:rgba(124,58,237,.35);color:#fde68a}
tr:nth-child(even) td{background:rgba(76,29,149,.16)}
.faq details{border-radius:4px;border-left:3px solid var(--magenta)}
.faq summary{font-family:Georgia,serif}
.k2{color:#fde68a}
h2.big{font-family:Georgia,serif;font-weight:700}
.chip{border-radius:4px;border-style:dashed}

@media(min-width:760px){.steps{grid-template-columns:repeat(4,1fr)}}

/* V5 AUDIT: official logo, filmstrip dock, admission-ledger checker */
html{scroll-padding-top:92px;scroll-padding-bottom:118px}body{padding-bottom:calc(96px + env(safe-area-inset-bottom))}
@media(min-width:860px){body{padding-bottom:0}}
::selection{background:#22d3ee;color:#160a33}
a,button,input{scroll-margin-top:96px;scroll-margin-bottom:122px;-webkit-tap-highlight-color:transparent}
a:focus-visible,button:focus-visible,input:focus-visible,summary:focus-visible{outline:3px solid #67e8f9;outline-offset:3px}
nav{position:sticky;top:10px;z-index:60;margin-top:10px;border:1px solid rgba(196,181,253,.28);border-radius:20px;background:linear-gradient(120deg,rgba(24,12,56,.9),rgba(12,7,32,.86));backdrop-filter:blur(18px) saturate(1.25);box-shadow:0 18px 46px rgba(0,0,0,.38),inset 0 1px 0 rgba(255,255,255,.1)}
.brand{gap:11px}.brand-logo{width:42px;height:42px;flex:0 0 42px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 1px rgba(103,232,249,.65),0 0 24px rgba(124,58,237,.75)}
.brand small{display:block;margin-top:3px;color:#a5f3fc;font-size:8px;letter-spacing:.3em}
nav .links a{padding:9px 10px;border-radius:999px}nav .links a:hover{background:rgba(124,58,237,.28)}
@media(max-width:560px){nav{margin-left:10px;margin-right:10px;padding:10px 12px}.pill{display:none}.brand{font-size:14px}.brand-logo{width:40px;height:40px;flex-basis:40px}}
.tabbar{left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom));display:grid;grid-template-columns:repeat(5,1fr);gap:3px;padding:12px 7px;border-radius:20px;border-color:rgba(196,181,253,.42);background:linear-gradient(180deg,rgba(35,18,78,.94),rgba(10,6,26,.96));box-shadow:0 22px 54px rgba(0,0,0,.58),inset 0 1px 0 rgba(255,255,255,.12)}
.tabbar::before,.tabbar::after{content:"";position:absolute;left:14px;right:14px;height:7px;background-image:radial-gradient(circle,rgba(245,242,255,.82) 2px,transparent 2.6px);background-size:18px 7px;background-repeat:repeat-x;opacity:.55}
.tabbar::before{top:3px}.tabbar::after{bottom:3px}
.tabbar a{position:relative;display:flex;min-width:0;flex-direction:column;align-items:center;justify-content:center;gap:3px;padding:7px 2px 6px;border-radius:13px;font-size:9px;letter-spacing:.11em;line-height:1}
.tabbar svg{width:20px;height:20px;stroke:currentColor;fill:none;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.tabbar a.on{color:#160a33;background:linear-gradient(120deg,#67e8f9,#c4b5fd 52%,#f0abfc);box-shadow:0 8px 24px rgba(34,211,238,.34)}
.tabbar a.on::after{content:"";position:absolute;bottom:3px;width:18px;height:2px;border-radius:2px;background:#160a33;opacity:.55}
@media(min-width:860px){.tabbar{display:none}}
.checker{scroll-margin-top:92px;scroll-margin-bottom:118px;padding:0!important;overflow:hidden;border-radius:22px;background:linear-gradient(155deg,rgba(62,28,128,.82),rgba(15,8,38,.94) 58%)}
.checker::before{z-index:2}
.checker-head{display:flex;align-items:center;gap:15px;padding:28px 22px 18px;border-bottom:1px dashed rgba(196,181,253,.38)}
.checker-logo{width:64px;height:64px;flex:0 0 64px;border-radius:50%;object-fit:cover;box-shadow:0 0 0 1px rgba(103,232,249,.7),0 14px 34px rgba(0,0,0,.45)}
.checker-head span{display:block;color:#fde68a;font-size:9px;font-weight:900;letter-spacing:.3em}
.checker-head h2{margin:5px 0 4px;color:#fff;font-family:Georgia,serif;font-size:clamp(24px,6vw,34px);letter-spacing:0;line-height:1.05}
.checker-head p{color:var(--mut);font-size:13px;line-height:1.45}
.seat-stamp{margin-left:auto;flex:0 0 auto;border:2px solid rgba(253,230,138,.75);border-radius:50%;width:58px;height:58px;display:grid;place-items:center;color:#fde68a;font-family:Georgia,serif;font-style:italic;font-weight:800;transform:rotate(-8deg)}
.flow{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:0;padding:16px 22px 4px;list-style:none}
.flow li{position:relative;display:flex;align-items:center;gap:8px;color:#8b80b8;font-size:11px;font-weight:900;letter-spacing:.12em;text-transform:uppercase}
.flow li:not(:last-child)::after{content:"";height:1px;flex:1;margin:0 10px;background:linear-gradient(90deg,rgba(196,181,253,.55),rgba(196,181,253,.12))}
.flow i{width:28px;height:28px;flex:0 0 28px;display:grid;place-items:center;border:1px solid rgba(196,181,253,.45);border-radius:50%;font-style:normal;background:rgba(10,6,24,.55)}
.flow li.active{color:#fff}.flow li.active i{color:#160a33;background:linear-gradient(120deg,#67e8f9,#f0abfc);border-color:transparent;box-shadow:0 0 22px rgba(34,211,238,.45)}
.flow li.done{color:#a5f3fc}.flow li.done i{color:#082f3a;background:#67e8f9}
.checker-form{padding:16px 22px 0}.checker-form label{display:block;margin-bottom:8px;color:#d9d2ff;font-size:11px;font-weight:900;letter-spacing:.18em}
.wallet-row{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:9px}
.wallet-row input{min-width:0;height:56px;border:1px solid rgba(196,181,253,.48);border-radius:15px;background:rgba(5,3,18,.78);color:#fff;padding:0 15px;font:14px ui-monospace,Menlo,monospace;box-shadow:inset 0 2px 12px rgba(0,0,0,.35)}
.wallet-row input::placeholder{color:#766ca3}.wallet-row button{min-height:56px;border:0;border-radius:15px;padding:0 20px;color:#160a33;background:linear-gradient(120deg,#67e8f9,#c4b5fd);font-weight:900;cursor:pointer}
.wallet-row button:disabled{opacity:.55;cursor:wait}.form-hint{margin-top:9px;color:#8b80b8;font-size:12px;line-height:1.5}
.result{margin:18px 22px 0;padding:18px;border:1px dashed rgba(103,232,249,.62);border-radius:18px;background:radial-gradient(120% 160% at 0 0,rgba(34,211,238,.16),transparent 55%),rgba(8,20,38,.42)}
.result[hidden]{display:none}.result.err{border-color:rgba(248,113,113,.65);background:rgba(80,18,36,.28)}
.result-main{display:flex;gap:14px;align-items:flex-start}.result-icon{width:46px;height:46px;flex:0 0 46px;display:grid;place-items:center;border-radius:50%;color:#082f3a;background:radial-gradient(circle at 32% 28%,#cffafe,#22d3ee 62%,#0e7490);font-size:23px;font-weight:950;box-shadow:0 0 26px rgba(34,211,238,.5)}
.result.err .result-icon{background:radial-gradient(circle at 32% 28%,#fecdd3,#fb7185 62%,#9f1239);color:#fff}
.result h3{font-family:Georgia,serif;font-size:23px;line-height:1.12}.result p{margin-top:5px;color:#c9c0ef;font-size:13px;line-height:1.55}
.result-metrics{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:16px}
.result-metrics div{border-top:1px solid rgba(196,181,253,.32);padding-top:10px}.result-metrics span{display:block;color:#8b80b8;font-size:9px;font-weight:900;letter-spacing:.18em}.result-metrics b{display:block;margin-top:4px;color:#fff;font-size:16px}
.checker-actions{display:grid;gap:10px;padding:18px 22px 0}
.checker-actions .follow,.checker-actions .share{margin:0;min-height:56px;display:flex;align-items:center;justify-content:center;border-radius:15px;padding:14px 16px;font-size:15px}
.checker-actions .follow{border-color:rgba(103,232,249,.62);background:linear-gradient(120deg,rgba(8,145,178,.34),rgba(124,58,237,.28))}
.checker-actions .share:disabled{opacity:.42;filter:saturate(.45)}
.gate{padding:11px 22px 0}
.pinned{display:flex;align-items:center;justify-content:center;gap:10px;flex-wrap:wrap;margin:18px 22px 22px;padding:13px;border-top:1px dashed rgba(196,181,253,.35);color:#a99fd0;font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase}
.pinned b{color:#fde68a}.pinned i{width:4px;height:4px;border-radius:50%;background:#e879f9}
@media(max-width:520px){.checker-head{padding:25px 17px 16px}.checker-logo{width:54px;height:54px;flex-basis:54px}.seat-stamp{display:none}.flow,.checker-form,.checker-actions{padding-left:17px;padding-right:17px}.result{margin-left:17px;margin-right:17px}.gate{padding-left:17px;padding-right:17px}.pinned{margin-left:17px;margin-right:17px}.wallet-row{grid-template-columns:1fr}.wallet-row button{width:100%}.flow li{font-size:9px;gap:5px}.flow i{width:25px;height:25px;flex-basis:25px}.flow li:not(:last-child)::after{margin:0 5px}}
.doc{padding-top:48px}.doc h1{font-family:Georgia,serif;line-height:1.05}.doc a{color:#a5f3fc}
.doc table{display:block;overflow-x:auto}.doc table tbody{display:table;width:100%}
footer.site{text-align:left;letter-spacing:normal;font-size:14px;font-weight:400}footer.site a{letter-spacing:normal}.footer-brand{display:flex;align-items:center;gap:12px;margin-bottom:14px}.footer-brand img{width:48px;height:48px;border-radius:50%;object-fit:cover}.footer-brand b{letter-spacing:.22em}
/* V6 PROGRAMME: cream admission ticket, seat rows, film frames, credits roll */
:root{--paper:#f7edd8;--paper2:#efe0c2;--ink:#22103f;--ink2:#4a3573;--stamp:#c026d3;--gold:#b8860b}
body{background:radial-gradient(120% 60% at 50% -10%,#2b1656 0%,#150a30 55%,#0d0620 100%)}
section.blk{padding-top:56px}
.k2{display:flex;align-items:center;gap:14px;color:#fde68a}
.k2::after{content:"";flex:1;height:1px;background:repeating-linear-gradient(90deg,rgba(253,230,138,.55) 0 7px,transparent 7px 14px)}
h2.big{font-size:clamp(34px,8vw,58px);letter-spacing:.01em}
.lead{font-size:16.5px}
.chips{gap:8px}
.chip{background:transparent;border:1px dashed rgba(253,230,138,.5);color:#f3e9cf;padding:9px 13px;font-size:11px;letter-spacing:.14em}
.chip b{color:#67e8f9}
/* checker = printed admission ticket */
.checker{background:linear-gradient(168deg,var(--paper) 0%,#f3e5c8 70%,var(--paper2) 100%);color:var(--ink);border-radius:14px;border:1px solid #d9c491;box-shadow:0 34px 80px rgba(0,0,0,.62),inset 0 1px 0 #fffdf4}
.checker::before{left:0;right:auto;top:0;bottom:0;width:26px;height:auto;background-color:#e9d7ae;background-image:radial-gradient(circle at 13px 13px,#150a30 5px,transparent 5.6px);background-size:26px 30px;background-repeat:repeat-y;filter:none;border-right:2px dashed #c9ab63}
.checker::after{content:"ADMIT ONE · CINENOTE · INK";position:absolute;right:10px;top:50%;transform:translateY(-50%) rotate(90deg);transform-origin:center;font-size:9px;font-weight:900;letter-spacing:.42em;color:rgba(74,53,115,.55);white-space:nowrap}
.checker-head{padding:26px 34px 16px 48px;border-bottom:2px dashed #c9ab63}
.checker-logo{box-shadow:0 0 0 2px var(--paper),0 0 0 3.5px #8b6fc7,0 12px 26px rgba(34,16,63,.35)}
.checker-head span{color:var(--stamp)}
.checker-head h2{color:var(--ink)}
.checker-head p{color:var(--ink2);font-weight:600}
.seat-stamp{border-color:var(--stamp);color:var(--stamp);background:rgba(192,38,211,.07)}
.flow{padding:18px 34px 2px 48px}
.flow li{color:#8a76ad}
.flow li:not(:last-child)::after{background:repeating-linear-gradient(90deg,#b79c5e 0 5px,transparent 5px 10px);height:2px}
.flow i{border:1.5px solid #a98fd0;background:#fff8e8;color:var(--ink2)}
.flow li.active{color:var(--ink)}
.flow li.active i{background:var(--ink);color:#fde68a;border-color:var(--ink);box-shadow:0 8px 20px rgba(34,16,63,.35)}
.flow li.done{color:#0e7490}.flow li.done i{background:#67e8f9;color:#083344;border-color:#0e7490}
.checker-form{padding:18px 34px 0 48px}
.checker-form label{color:var(--ink2)}
.wallet-row input{background:#fffdf4;border:1.5px solid #b79c5e;color:var(--ink);box-shadow:inset 0 2px 8px rgba(120,90,20,.14)}
.wallet-row input::placeholder{color:#a08b5f}
.wallet-row input:focus{border-color:#7c3aed;outline:3px solid rgba(124,58,237,.25)}
.wallet-row button{background:var(--ink);color:#fde68a;letter-spacing:.04em;box-shadow:0 12px 26px rgba(34,16,63,.35)}
.form-hint{color:#7a6742}
.result{margin:18px 34px 0 48px;border:2px dashed #0e7490;background:rgba(103,232,249,.14);border-radius:12px}
.result.err{border-color:#e11d48;background:rgba(225,29,72,.08)}
.result h3{color:var(--ink)}.result p{color:var(--ink2)}
.result-metrics div{border-top:1.5px dashed #b79c5e}
.result-metrics span{color:#7a6742}.result-metrics b{color:var(--ink);font-family:Georgia,serif;font-size:19px}
.checker-actions{padding:18px 34px 0 48px}
.checker-actions .follow{background:#fffdf4;border:1.5px solid var(--ink);color:var(--ink);box-shadow:4px 4px 0 var(--ink)}
.checker-actions .follow:active{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--ink)}
.checker-actions .share{background:linear-gradient(115deg,#7c3aed,#c026d3);color:#fff;border:0;box-shadow:0 16px 34px rgba(192,38,211,.38);font-weight:900;border-radius:15px;min-height:58px;cursor:pointer}
.checker-actions .share:disabled{background:#d8c9a3;color:#8a76ad;box-shadow:none}
.gate{padding:12px 34px 0 48px;color:var(--ink2)}
.gate b{color:var(--stamp)}
.pinned{margin:18px 34px 24px 48px;border-top:2px dashed #c9ab63;color:#7a6742}
.pinned b{color:var(--stamp)}.pinned i{background:#b8860b}
@media(max-width:520px){
 .checker::before{width:20px;background-size:20px 28px;background-image:radial-gradient(circle at 10px 12px,#150a30 4px,transparent 4.6px)}
 .checker::after{display:none}
 .checker-head{padding:24px 18px 15px 36px}
 .flow,.checker-form,.checker-actions{padding-left:36px;padding-right:18px}
 .result{margin-left:36px;margin-right:18px}
 .gate{padding-left:36px;padding-right:18px}
 .pinned{margin-left:36px;margin-right:18px}
 .wallet-row{grid-template-columns:minmax(0,1fr) auto}
 .wallet-row button{width:auto;padding:0 16px}
 .wallet-row input{font-size:13px;padding:0 12px}
}
/* platforms = programme listings */
.platforms{gap:10px}
.plat{background:linear-gradient(180deg,#241148,#150a30 78%);border:1px solid rgba(253,230,138,.32);border-radius:12px;padding:38px 8px 48px;clip-path:none}
.plat::before{height:16px;background-image:radial-gradient(circle at 9px 8px,rgba(247,237,216,.9) 3px,transparent 3.6px);background-size:24px 16px;opacity:.85}
.plat::after{bottom:36px;border-top:1.5px dashed rgba(253,230,138,.45)}
.plat img{border-radius:18px;padding:7px}
.plat h3{color:#f7edd8}
.plat p{color:#c9bce8}
.plat a{color:#fde68a;bottom:13px}
/* panels = seat rows */
.panel{background:linear-gradient(180deg,#241148,#150a30 82%);border:1px solid rgba(196,181,253,.32);border-radius:12px;padding:40px 22px 26px}
.panel::before{height:16px;background-image:radial-gradient(circle at 9px 8px,rgba(247,237,216,.85) 3px,transparent 3.6px);background-size:24px 16px;opacity:.8}
.panel::after{display:none}
.panel .num{font-size:42px;background:linear-gradient(92deg,#fde68a,#f0abfc);-webkit-background-clip:text;background-clip:text}
.panel h3{color:#67e8f9}
.panel p{color:#c9bce8}
/* timeline = film frames */
.timeline{gap:12px}
.tl{background:linear-gradient(180deg,#1d0f42,#120826);border:1px solid rgba(196,181,253,.3);border-radius:10px;padding:26px 20px 20px 58px;border-bottom:1px solid rgba(196,181,253,.3)}
.tl::before{left:20px;top:28px;width:12px;height:12px;background:#fde68a;box-shadow:0 0 16px rgba(253,230,138,.9)}
.tl::after{content:"";position:absolute;left:0;right:0;top:0;height:12px;background-image:radial-gradient(circle at 8px 6px,rgba(247,237,216,.8) 2.6px,transparent 3.2px);background-size:22px 12px;background-repeat:repeat-x;opacity:.75}
.tl{position:relative;overflow:hidden}
.tl .t{font-size:15px;min-width:74px}
.tl p{color:#c9bce8}
/* table = credits roll */
table{border:1px solid rgba(253,230,138,.35);border-radius:12px;background:#150a30}
th{background:#241148;color:#fde68a;letter-spacing:.22em}
td{color:#efe7ff;font-family:Georgia,serif;font-size:16px}
tr:nth-child(even) td{background:rgba(124,58,237,.12)}
/* faq = intermission cards */
.faq details{background:linear-gradient(180deg,#1d0f42,#120826);border:1px solid rgba(196,181,253,.3);border-left:4px solid #fde68a;border-radius:10px;padding:18px 20px}
.faq summary{font-size:17px;color:#f7edd8}
.faq p{color:#c9bce8}
/* dock refine */
.tabbar{border-radius:18px;padding:11px 6px}
.tabbar a.on{background:linear-gradient(120deg,#fde68a,#f0abfc)}
footer.site{border-top:2px dashed rgba(253,230,138,.35)}
.doc h2{font-family:Georgia,serif;color:#f7edd8}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important}}

/* V7 SUPER MAX SMOOTH: motion system, sheen, lift, programme polish */
html{scroll-behavior:smooth}
body{overflow-x:clip}
body::before{content:"";position:fixed;left:0;top:0;height:3px;width:100%;z-index:90;transform-origin:0 50%;transform:scaleX(var(--scroll,0));background:linear-gradient(90deg,#67e8f9,#c4b5fd,#f0abfc,#fde68a);box-shadow:0 0 18px rgba(240,171,252,.65)}
::selection{background:#fde68a;color:#22103f}
::-webkit-scrollbar{width:10px}::-webkit-scrollbar-track{background:#0d0620}::-webkit-scrollbar-thumb{background:linear-gradient(#7c3aed,#c026d3);border-radius:8px;border:2px solid #0d0620}
.hero-copy{animation:heroIn 1.1s cubic-bezier(.16,1,.3,1) both}
.hero-copy .kicker{animation:heroIn 1s .12s cubic-bezier(.16,1,.3,1) both}
.hero-copy h1{animation:heroIn 1.15s .2s cubic-bezier(.16,1,.3,1) both}
.hero-copy .sub{animation:heroIn 1.15s .34s cubic-bezier(.16,1,.3,1) both}
@keyframes heroIn{from{opacity:0;transform:translateY(26px);filter:blur(8px)}to{opacity:1;transform:none;filter:none}}
.grad{background-size:220% 100%;animation:gradShift 7s ease-in-out infinite alternate}
@keyframes gradShift{from{background-position:0% 50%}to{background-position:100% 50%}}
.rv{opacity:0;transform:translateY(30px) scale(.985);filter:blur(6px);transition:opacity .9s cubic-bezier(.16,1,.3,1),transform .9s cubic-bezier(.16,1,.3,1),filter .9s cubic-bezier(.16,1,.3,1);transition-delay:var(--d,0ms);will-change:opacity,transform}
.rv.in{opacity:1;transform:none;filter:none}
section.blk{position:relative}
section.blk::before{content:"";position:absolute;inset:18px 6px auto;height:1px;background:linear-gradient(90deg,transparent,rgba(253,230,138,.35),rgba(103,232,249,.3),transparent)}
.k2::after{transform-origin:left;transition:transform 1.2s cubic-bezier(.16,1,.3,1) .15s}
section.blk.rv .k2::after{transform:scaleX(0)}
section.blk.rv.in .k2::after{transform:scaleX(1)}
h2.big{text-wrap:balance;text-shadow:0 18px 50px rgba(124,58,237,.35)}
.lead{text-wrap:pretty}
.chip{transition:transform .45s cubic-bezier(.16,1,.3,1),border-color .45s,background .45s,color .45s;cursor:default}
.chip:hover{transform:translateY(-3px) rotate(-.6deg);border-color:#fde68a;background:rgba(253,230,138,.1);color:#fff}
.checker{transition:transform .7s cubic-bezier(.16,1,.3,1),box-shadow .7s}
.checker:hover{transform:translateY(-4px) rotate(-.12deg);box-shadow:0 44px 96px rgba(0,0,0,.68),0 0 0 1px rgba(253,230,138,.35),inset 0 1px 0 #fffdf4}
.checker .sheen{position:absolute;inset:0;pointer-events:none;background:linear-gradient(115deg,transparent 32%,rgba(255,255,255,.5) 48%,transparent 62%);transform:translateX(-130%);z-index:3}
.checker:hover .sheen{animation:sheen 1.5s cubic-bezier(.16,1,.3,1)}
@keyframes sheen{to{transform:translateX(130%)}}
.seat-stamp{animation:stampPulse 3.6s ease-in-out infinite}
@keyframes stampPulse{0%,100%{transform:rotate(-8deg) scale(1)}50%{transform:rotate(-5deg) scale(1.06)}}
.flow i{transition:all .55s cubic-bezier(.16,1,.3,1)}
.wallet-row input{transition:border-color .4s,box-shadow .4s,transform .4s}
.wallet-row input:focus{transform:translateY(-1px)}
.wallet-row button,.checker-actions .follow,.checker-actions .share{transition:transform .45s cubic-bezier(.16,1,.3,1),box-shadow .45s,filter .45s,background .45s}
.wallet-row button:hover:not(:disabled),.checker-actions .share:hover:not(:disabled){transform:translateY(-2px);filter:brightness(1.08)}
.wallet-row button:active:not(:disabled),.checker-actions .share:active:not(:disabled){transform:translateY(0) scale(.985)}
.checker-actions .follow:hover{transform:translate(-2px,-2px);box-shadow:6px 6px 0 var(--ink)}
.result:not([hidden]){animation:resultPop .75s cubic-bezier(.16,1,.3,1) both}
@keyframes resultPop{from{opacity:0;transform:translateY(16px) scale(.97) rotate(-.4deg)}to{opacity:1;transform:none}}
.result-icon{animation:iconPop .8s .12s cubic-bezier(.34,1.56,.64,1) both}
@keyframes iconPop{from{transform:scale(.4) rotate(-24deg);opacity:0}to{transform:none;opacity:1}}
.plat,.panel,.tl,.faq details{transition:transform .65s cubic-bezier(.16,1,.3,1),border-color .65s,box-shadow .65s,background .65s}
.plat:hover,.panel:hover,.tl:hover{transform:translateY(-7px);border-color:rgba(253,230,138,.75);box-shadow:0 30px 64px rgba(0,0,0,.5),0 0 34px rgba(124,58,237,.28)}
.plat img{transition:transform .65s cubic-bezier(.16,1,.3,1),box-shadow .65s}
.plat:hover img{transform:translateY(-4px) scale(1.07) rotate(-2deg);box-shadow:0 18px 36px rgba(0,0,0,.55),0 0 26px rgba(103,232,249,.35)}
.panel .num{transition:transform .65s cubic-bezier(.16,1,.3,1)}
.panel:hover .num{transform:translateY(-3px) scale(1.04)}
.tl::before{transition:box-shadow .5s,transform .5s}
.tl:hover::before{transform:scale(1.35);box-shadow:0 0 26px rgba(253,230,138,1)}
table{box-shadow:0 26px 60px rgba(0,0,0,.42)}
tbody tr,table tr{transition:background .4s}
table tr:hover td{background:rgba(253,230,138,.1);color:#fff}
.faq details:hover{transform:translateY(-3px);border-color:rgba(253,230,138,.6)}
.faq summary{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:16px}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";flex:0 0 auto;width:30px;height:30px;display:grid;place-items:center;border:1px solid rgba(253,230,138,.55);border-radius:50%;color:#fde68a;font-family:inherit;transition:transform .55s cubic-bezier(.16,1,.3,1),background .55s}
.faq details[open] summary::after{transform:rotate(45deg);background:rgba(253,230,138,.16)}
.faq details[open] p{animation:faqIn .6s cubic-bezier(.16,1,.3,1) both}
@keyframes faqIn{from{opacity:0;transform:translateY(-8px)}to{opacity:1;transform:none}}
nav{transition:transform .6s cubic-bezier(.16,1,.3,1),box-shadow .6s,background .6s}
nav.scrolled{box-shadow:0 24px 58px rgba(0,0,0,.52),inset 0 1px 0 rgba(255,255,255,.14)}
.brand-logo{transition:transform .7s cubic-bezier(.16,1,.3,1)}
.brand:hover .brand-logo{transform:rotate(-7deg) scale(1.07)}
nav .links a{transition:background .4s,color .4s,transform .4s}
nav .links a:hover{transform:translateY(-1px)}
.tabbar{transition:transform .6s cubic-bezier(.16,1,.3,1),box-shadow .6s}
.tabbar a{transition:color .45s,background .45s,transform .45s cubic-bezier(.16,1,.3,1)}
.tabbar a:active{transform:scale(.92)}
.tabbar a.on{box-shadow:0 10px 28px rgba(240,171,252,.4)}
footer.site a{transition:color .35s,transform .35s}
footer.site a:hover{color:#fde68a;transform:translateX(4px)}
.doc>*{animation:heroIn .9s cubic-bezier(.16,1,.3,1) both}
@media(max-width:520px){
 section.blk{padding-left:16px;padding-right:16px}
 .plat:hover,.panel:hover,.tl:hover{transform:translateY(-4px)}
 .checker:hover{transform:none}
}
@media(prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;filter:none}body::before{display:none}}

"""
CSS=style+extra_css
NAV="""<nav><a class="brand" href="/" style="color:#fff;text-decoration:none" aria-label="CINENOTE home"><img class="brand-logo" src="/img/logo-cinenote.jpg?v=8" width="42" height="42" alt="CINENOTE official logo"><span>CINENOTE<small>ONE NOTE PER SEAT</small></span></a>
<div class="links"><a href="/mint">MINT</a><a href="/collection">COLLECTION</a><a href="/tokenomics">TOKENOMICS</a><a href="/docs">DOCS</a><a href="/whitepaper">WHITEPAPER</a></div>
<div class="pill">INK · OPENSEA · HOOKIT</div></nav>"""
FOOT="""<footer class="site">
<div><div class="footer-brand"><img src="/img/logo-cinenote.jpg?v=8" width="48" height="48" alt="CINENOTE official logo"><b>CINENOTE</b></div><p>One note per seat. A generative cinema registry on Ink, curated from wallet history, settled onchain.</p></div>
<div><h4>PROJECT</h4><a href="/mint">Mint</a><a href="/collection">Collection</a><a href="/tokenomics">Tokenomics</a><a href="/whitepaper">Whitepaper</a><a href="/docs">Docs</a></div>
<div><h4>LEGAL</h4><a href="/about">About</a><a href="/terms">Terms of Use</a><a href="/privacy">Privacy Policy</a><a href="/disclaimer">Disclaimer</a></div>
<div><h4>NETWORK</h4><a href="https://x.com/cinenoteink" target="_blank" rel="noopener">X · @cinenoteink</a><a href="https://explorer.inkonchain.com" target="_blank" rel="noopener">Ink Explorer</a><a href="https://opensea.io" target="_blank" rel="noopener">OpenSea</a><a href="https://www.hookit.fun" target="_blank" rel="noopener">Hookit</a><a href="/llms.txt">llms.txt</a><a href="/skill.md">Agent Skill</a></div>
</footer>
<div class="tabbar" role="navigation" aria-label="Primary">
<a href="/" data-tab="/"><svg viewBox="0 0 24 24"><path d="M4 11.5 12 4l8 7.5"/><path d="M6.5 10v9h11v-9"/></svg>HOME</a>
<a href="/mint" data-tab="/mint"><svg viewBox="0 0 24 24"><path d="M4 8h16v3a2.5 2.5 0 0 0 0 5v3H4v-3a2.5 2.5 0 0 0 0-5z"/><path d="M14 8v11" stroke-dasharray="2 3"/></svg>MINT</a>
<a href="/collection" data-tab="/collection"><svg viewBox="0 0 24 24"><path d="M5 19V9a3 3 0 0 1 3-3h8a3 3 0 0 1 3 3v10"/><path d="M3 19h18M7 15h10"/></svg>SEATS</a>
<a href="/tokenomics" data-tab="/tokenomics"><svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M9 8.5h6M9 15.5h6M12 6v12"/></svg>$CINE</a>
<a href="/docs" data-tab="/docs"><svg viewBox="0 0 24 24"><path d="M6 3h9l4 4v14H6z"/><path d="M15 3v5h5M9 13h6M9 17h6"/></svg>DOCS</a>
</div>
<script>(function(){var p=location.pathname.replace(/\.html$/,'').replace(/\/$/,'')||'/';document.querySelectorAll('.tabbar a').forEach(function(a){var on=a.dataset.tab===p;a.classList.toggle('on',on);if(on)a.setAttribute('aria-current','page');});
var els=document.querySelectorAll('section.blk,.checker,.chip,.plat,.panel,.tl,.faq details,.doc>*');
els.forEach(function(el,i){el.classList.add('rv');el.style.setProperty('--d',((i%4)*90)+'ms');});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12,rootMargin:'0px 0px -6% 0px'});els.forEach(function(el){io.observe(el);});}else{els.forEach(function(el){el.classList.add('in');});}
var nav=document.querySelector('nav'),tick=false;
function onScroll(){var h=document.documentElement,max=h.scrollHeight-h.clientHeight;h.style.setProperty('--scroll',max>0?(h.scrollTop/max):0);if(nav)nav.classList.toggle('scrolled',h.scrollTop>24);tick=false;}
addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(onScroll);}},{passive:true});onScroll();
})();</script>"""
def page(title,desc,body,script=""):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="https://cinenote.de/"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:site" content="@cinenoteink"><meta property="og:image" content="https://www.cinenote.de/img/logo-cinenote.jpg?v=8"><meta name="twitter:image" content="https://www.cinenote.de/img/logo-cinenote.jpg?v=8">
<link rel="icon" type="image/jpeg" href="/img/logo-cinenote.jpg?v=8"><link rel="apple-touch-icon" href="/img/logo-cinenote.jpg?v=8">
<style>{CSS}</style></head><body>{NAV}{body}{FOOT}{script}</body></html>"""

checker_js="""
<script>
const SNAP=64447000, RPCS=['https://rpc-gel.inkonchain.com','https://rpc-qnd.inkonchain.com'];
let alloc=null, checkedWallet='', followed=localStorage.getItem('cinenote-followed')==='1', hookitSet=null;
const $=id=>document.getElementById(id);
async function rpcNonce(addr){
 let last;
 for(const url of RPCS){
  try{
   const ctl=new AbortController(), timer=setTimeout(()=>ctl.abort(),7000);
   const r=await fetch(url,{method:'POST',headers:{'content-type':'application/json'},signal:ctl.signal,body:JSON.stringify({jsonrpc:'2.0',id:1,method:'eth_getTransactionCount',params:[addr,'0x'+SNAP.toString(16)]})});
   clearTimeout(timer); if(!r.ok)throw new Error('RPC '+r.status);
   const j=await r.json(); if(j.error||typeof j.result!=='string')throw new Error('RPC result');
   return parseInt(j.result,16);
  }catch(e){last=e;}
 }
 throw last||new Error('RPC unavailable');
}
async function hookitEligible(addr){
 try{
  if(!hookitSet){const r=await fetch('/hookit-eligible.json?v=8');if(!r.ok)throw 0;const j=await r.json();hookitSet=new Set(j.wallets);}
  return hookitSet.has(addr.toLowerCase());
 }catch(e){return false;}
}
function setFlow(){
 const check=$('flowCheck'),follow=$('flowFollow'),reserve=$('flowReserve');
 check.className=alloc===null?'active':'done'; check.querySelector('i').textContent=alloc===null?'1':'✓';
 follow.className=followed?'done':(alloc!==null?'active':''); follow.querySelector('i').textContent=followed?'✓':'2';
 reserve.className=(alloc>0&&followed)?'active':''; reserve.querySelector('i').textContent='3';
 const share=$('shareBtn'),gate=$('gateNote');
 share.disabled=!(alloc>0&&followed);
 if(alloc===null)gate.innerHTML='Check wallet first, then follow <b>@cinenoteink</b>. Reservation share unlocks after both steps.';
 else if(alloc===0)gate.innerHTML='Wallet has no WL allocation from snapshot rules. Follow <b>@cinenoteink</b> for public seat announcements.';
 else if(!followed)gate.innerHTML='Allocation found. Follow official account <b>@cinenoteink</b> to unlock reservation share.';
 else gate.innerHTML='Ready. Share reservation, then like, repost, and comment on pinned post from <b>@cinenoteink</b>.';
}
function showResult(kind,title,body,allocation,nonce,tier){
 const box=$('result');box.hidden=false;box.classList.toggle('err',kind==='err');
 $('resultIcon').textContent=kind==='ok'?'✓':(kind==='err'?'!':'×');
 $('resultTitle').textContent=title;$('resultBody').textContent=body;
 $('metricAlloc').textContent=allocation;$('metricNonce').textContent=nonce;$('metricTier').textContent=tier;
}
function resetCheck(){
 alloc=null;checkedWallet='';$('result').hidden=true;setFlow();
}
async function checkWallet(ev){
 ev.preventDefault();
 const addr=$('wallet').value.trim(),btn=$('checkBtn');
 if(!/^0x[0-9a-fA-F]{40}$/.test(addr)){alloc=0;checkedWallet='';showResult('err','Invalid wallet address','Paste a full EVM address: 42 characters, starting 0x. No transaction or signature is requested.','·','·','·');setFlow();return;}
 btn.disabled=true;btn.textContent='Reading ledger…';
 showResult('wait','Reading Ink ledger…','Snapshot block 64,447,000. Checking Ink history and Hookit tier in parallel.','…','…','…');
 try{
  const [rpcRes,hookit]=await Promise.allSettled([rpcNonce(addr),hookitEligible(addr)]).then(r=>[r[0],r[1].status==='fulfilled'&&r[1].value]);
  if(rpcRes.status!=='fulfilled'&&!hookit)throw rpcRes.reason;
  const nonce=rpcRes.status==='fulfilled'?rpcRes.value:null;
  checkedWallet=addr.toLowerCase();localStorage.setItem('cinenote-wallet',addr);
  if(hookit){alloc=10;showResult('ok','WL reserved · NFT ×10','Hookit history tier confirmed from snapshot registry. Each minted seat carries a $CINE allocation. Signed pass verification completes at mint.','×10',nonce===null?'·':String(nonce),'Hookit');}
  else if(nonce>=5){alloc=3;showResult('ok','WL reserved · NFT ×3',nonce+' Ink transactions before snapshot. Each minted seat carries a $CINE allocation.','×3',String(nonce),'Ink');}
  else{alloc=0;showResult('none','No WL allocation found',nonce+' Ink transactions before snapshot and no Hookit tier record. Eligibility needs 5 Ink transactions or 3 Hookit transactions before snapshot.','×0',String(nonce),'None');}
 }catch(e){alloc=null;showResult('err','Ledger read failed','Ink RPC did not answer from either endpoint. Eligibility remains onchain; retry in a moment.','·','·','·');}
 btn.disabled=false;btn.textContent='Check seat';setFlow();
}
function shareX(){
 if(!(alloc>0&&followed))return;
 const text=['I reserve one CINENOTE seat on Ink.','','One screening. One note. One record of attention preserved onchain.','','WL reserved: NFT ×'+alloc+' plus $CINE airdrop allocation.','','@cinenoteink @opensea @hookitfun @inkonchain','','https://cinenote.de'].join('\\n');
 window.open('https://twitter.com/intent/tweet?text='+encodeURIComponent(text),'_blank','noopener');
 $('gateNote').innerHTML='Reservation post opened. Finish pinned-post steps: like, repost, comment wallet plus one film line.';
}
$('checkerForm').addEventListener('submit',checkWallet);
$('wallet').addEventListener('input',()=>{if($('wallet').value.trim().toLowerCase()!==checkedWallet)resetCheck();});
$('shareBtn').addEventListener('click',shareX);
$('followBtn').addEventListener('click',()=>{followed=true;localStorage.setItem('cinenote-followed','1');setFlow();});
const saved=localStorage.getItem('cinenote-wallet');if(saved)$('wallet').value=saved;
setFlow();
</script>"""

home_body="""
<section class="hero"><div id="stage"></div><div class="hero-fade"></div><div class="grain"></div>
<div class="hero-copy"><div class="kicker">NOW SHOWING · ONE NOTE PER SEAT · INK</div>
<h1>Your seat.<br>Your <span class="grad">note.</span><br>Onchain.</h1>
<p class="sub">A generative cinema registry on Ink. Wallet history earns a seat, each seat carries one film line, each minted seat carries a $CINE allocation.</p></div></section>
<div class="wrap">
<div class="chips"><span class="chip">5,000 SEATS</span><span class="chip">FOIL <b>PREMIERE 25</b></span><span class="chip">INK × OPENSEA × HOOKIT</span><span class="chip">FREE MINT</span></div>
<div class="card checker" id="checker"><span class="sheen" aria-hidden="true"></span>
<div class="checker-head"><img class="checker-logo" src="/img/logo-cinenote.jpg?v=8" width="64" height="64" alt="CINENOTE official logo"><div><span>ADMISSION LEDGER</span><h2>Check wallet eligibility</h2><p>Snapshot block 64,447,000 · Ink history ×3 · Hookit history ×10</p></div><div class="seat-stamp" aria-hidden="true">WL</div></div>
<ol class="flow" aria-label="Reservation steps"><li id="flowCheck" class="active"><i>1</i><span>Check</span></li><li id="flowFollow"><i>2</i><span>Follow</span></li><li id="flowReserve"><i>3</i><span>Reserve</span></li></ol>
<form class="checker-form" id="checkerForm" novalidate>
<label for="wallet">WALLET ADDRESS</label>
<div class="wallet-row"><input class="wallet" id="wallet" placeholder="0x… paste wallet address" autocomplete="off" autocapitalize="none" spellcheck="false" inputmode="text"><button id="checkBtn" type="submit">Check seat</button></div>
<p class="form-hint">Read-only ledger check. No wallet connection, signature, or transaction.</p>
</form>
<div class="result" id="result" hidden aria-live="polite">
<div class="result-main"><span class="result-icon" id="resultIcon">✓</span><div><h3 id="resultTitle">WL status</h3><p id="resultBody"></p></div></div>
<div class="result-metrics"><div><span>ALLOCATION</span><b id="metricAlloc">·</b></div><div><span>INK TX AT SNAPSHOT</span><b id="metricNonce">·</b></div><div><span>TIER</span><b id="metricTier">·</b></div></div>
</div>
<div class="checker-actions">
<a class="follow" id="followBtn" href="https://x.com/cinenoteink" target="_blank" rel="noopener">Follow @cinenoteink on X</a>
<button class="share" id="shareBtn" type="button" disabled>Share on X to reserve WL</button>
</div>
<p class="gate" id="gateNote"></p>
<div class="pinned"><b>Pinned post</b><span>Like</span><i></i><span>Repost</span><i></i><span>Comment wallet + film line</span></div>
</div></div>

<section class="blk"><div class="k2">PLATFORMS</div>
<h2 class="big">One screening,<br>three houses.</h2>
<div class="platforms">
<div class="plat"><img src="__LOGO_INK__" width="52" height="52" alt="Ink"><h3>INK</h3><p>Chain of record. Seats mint and settle on Ink ledger.</p><a href="https://inkonchain.com" target="_blank" rel="noopener">@inkonchain</a></div>
<div class="plat"><img src="__LOGO_OS__" width="52" height="52" alt="OpenSea"><h3>OPENSEA</h3><p>Collection house. Seats list and trade on OpenSea.</p><a href="https://opensea.io" target="_blank" rel="noopener">@opensea</a></div>
<div class="plat"><img src="__LOGO_HK__" width="52" height="52" alt="Hookit"><h3>HOOKIT</h3><p>Token house. $CINE launches and trades on Hookit.</p><a href="https://www.hookit.fun" target="_blank" rel="noopener">@hookitfun</a></div>
</div></section>
<section class="blk"><div class="k2">01 · CURATORIAL PREMISE</div>
<h2 class="big">Cinema remembers<br>who sat down.</h2>
<p class="lead">CINENOTE treats a wallet as a viewing record. Eligibility reads transaction history from Ink ledger at a fixed snapshot block, so a fresh bot wallet cannot manufacture a past. Five Ink transactions before snapshot earn three seats. Three Hookit transactions earn ten seats, shown by checker and verified again at mint. Each seat mints free, each holder writes one cinenote, a single film line bound to a token ID and displayed in a public gallery.</p>
<div class="grid c3">
<div class="panel"><div class="num">5,000</div><h3>SEATS</h3><p>Generative cinema figures across nine traits. Supply fixed at contract level, no reserve mint beyond published allocation.</p></div>
<div class="panel"><div class="num">×3 / ×10</div><h3>WL ALLOCATION</h3><p>Ink history tier mints three. Hookit history tier mints ten. Allocation follows wallet history, never follower count.</p></div>
<div class="panel"><div class="num">1 seat</div><h3>ALLOCATION</h3><p>NFT mint settles on Ink, collection lists on OpenSea, $CINE trades on Hookit. Allocation claim follows token launch.</p></div>
</div></section>

<section class="blk"><div class="k2">02 · SEQUENCE</div>
<h2 class="big">NFT first.<br>Token follows.</h2>
<div class="timeline">
<div class="tl"><span class="t">ACT I</span><p><b>WL mint opens.</b> Eligible wallets mint free on Ink, gas only. Foil class revealed at mint from trait score.</p></div>
<div class="tl"><span class="t">ACT II</span><p><b>Collection lists on OpenSea, $CINE launches on Hookit.</b> Supply follows Hookit standard, 1 billion, paired with ETH, creator fee disclosed on token page.</p></div>
<div class="tl"><span class="t">ACT III</span><p><b>Allocation claim opens.</b> Each minted seat claims a fixed $CINE allocation. Unminted seats carry no allocation.</p></div>
<div class="tl"><span class="t">EPILOGUE</span><p><b>Notes gallery.</b> Holders inscribe one film line per seat. Lines rank by seat class, provenance stays onchain.</p></div>
</div></section>

<section class="blk"><div class="k2">03 · FOIL CLASSES</div>
<h2 class="big">Rarity, printed<br>as foil.</h2>
<table><tr><th>CLASS</th><th>SEATS</th><th>BASIS</th></tr>
<tr><td>Premiere</td><td>25</td><td>Highest trait score band</td></tr>
<tr><td>First Screening</td><td>125</td><td>Second score band</td></tr>
<tr><td>Matinee</td><td>500</td><td>Third score band</td></tr>
<tr><td>Regular Seat</td><td>4,350</td><td>Remaining supply</td></tr></table>
<p class="lead">Nine traits compose each figure: Character, Mood, Hat, Glasses, Snack, Ticket, Seat, Screening, Genre. Trait score maps to foil class at mint. Genre stays generic, no studio property, no poster art, no actor likeness.</p>
</section>

<section class="blk faq"><div class="k2">04 · QUESTIONS</div>
<h2 class="big">Before lights dim.</h2>
<details><summary>How is eligibility proven?</summary><p>Checker reads wallet nonce at snapshot block 64,447,000 directly from Ink RPC. Nonce counts transactions sent before snapshot. Hookit tier counts transactions to Hookit contracts and verifies at mint through a signed pass.</p></details>
<details><summary>What does a seat receive?</summary><p>One generative NFT, one cinenote slot, and one fixed $CINE allocation claimable after token launch. Allocation per seat publishes before mint opens.</p></details>
<details><summary>Is mint really free?</summary><p>WL mint price is zero. Wallet pays Ink network gas only. Secondary royalties and $CINE trading fees fund ongoing gallery and indexer costs, disclosed in docs.</p></details>
<details><summary>Can allocation be farmed?</summary><p>Snapshot sits in past, so new wallets cannot backdate history. Allocation binds to minted seats, claim requires holding a seat at claim time.</p></details>
</section>
"""
home=page("CINENOTE · Your seat. Your note. Onchain.","Generative cinema NFT on Ink. Check wallet eligibility, reserve WL, mint free, claim $CINE allocation after Hookit launch.",home_body,'<script src="/three.min.js?v=8"></script><script>'+scene+'</script>'+checker_js)
home=home.replace('__LOGO_INK__',LOGO_INK).replace('__LOGO_OS__',LOGO_OS).replace('__LOGO_HK__',LOGO_HK)
(root/'index.html').write_text(home)

def docpage(fname,title,desc,inner):
    body=f'<div class="doc"><div class="k2">CINENOTE · INK</div><h1>{title}</h1>{inner}</div>'
    (root/fname).write_text(page(f"{title} · CINENOTE",desc,body))

docpage('mint.html','Mint','CINENOTE WL mint on Ink, free, allocation by wallet history.',"""
<p class="lead">WL mint opens first, free, gas only on Ink. Eligibility: 5 Ink transactions before snapshot block 64,447,000 earns ×3 seats. 3 Hookit transactions earns ×10 seats, verified at mint with a signed pass.</p>
<h2>Before mint</h2><ul><li>Check wallet on home page, result reads live from Ink RPC.</li><li>Follow official account <a href="https://x.com/cinenoteink" target="_blank" rel="noopener" style="color:#a5f3fc">@cinenoteink</a> on X first.</li><li>Share reservation on X, mention @cinenoteink, then like, repost, and comment on pinned post with wallet plus one film line.</li><li>Keep ETH on Ink for gas. Mint price is zero.</li></ul>
<h2>After mint</h2><p>Collection lists on OpenSea for secondary trading. $CINE launches on Hookit, allocation claim follows, one fixed allocation per minted seat, holding required at claim time.</p>
<p>Mint contract address publishes here at launch. Any address circulating before launch announcement is unofficial.</p>""")
docpage('collection.html','Collection','5,000 generative cinema seats, nine traits, four foil classes.',"""
<p class="lead">5,000 seats. Nine traits: Character, Mood, Hat, Glasses, Snack, Ticket, Seat, Screening, Genre. Trait score assigns foil class at mint.</p>
<table><tr><th>CLASS</th><th>SEATS</th></tr><tr><td>Premiere</td><td>25</td></tr><tr><td>First Screening</td><td>125</td></tr><tr><td>Matinee</td><td>500</td></tr><tr><td>Regular Seat</td><td>4,350</td></tr></table>
<h2>One note per seat</h2><p>Each holder inscribes one film line bound to a token ID. Gallery displays lines by foil class, with wallet provenance and block timestamp. Lines stay editable by holder, history stays visible.</p>""")
docpage('tokenomics.html','Tokenomics','$CINE supply follows Hookit standard, allocation per minted seat.',"""
<p class="lead">$CINE launches on Hookit, Ink, paired with ETH. Supply follows Hookit standard: 1,000,000,000 tokens. Swap fee and creator share publish on launch page before trading opens.</p>
<h2>Allocation</h2><p>Each minted CINENOTE seat carries one fixed $CINE allocation. Claim opens after token launch. Allocation size per seat publishes before mint opens, computed from a fixed airdrop pool divided by 5,000 seats. Unclaimed allocation after claim window returns to community pool by published rule.</p>
<h2>Sequence discipline</h2><p>NFT mint first, OpenSea listing for collection, $CINE on Hookit, allocation claim after token launch. Sequence gives seats time to distribute before allocation moves, reducing instant dump pressure from a single wallet.</p>""")
docpage('whitepaper.html','Whitepaper','CINENOTE curatorial premise, eligibility model, sequence, risks.',"""
<h2>Premise</h2><p>Cinema is a ledger of attendance. CINENOTE converts wallet history on Ink into cinema seats, each seat a generative figure plus one inscribed film line. Provenance replaces follower metrics as distribution basis.</p>
<h2>Eligibility model</h2><p>Snapshot block 64,447,000. Wallet nonce at snapshot counts Ink transactions sent before snapshot. Five or more earns ×3. Hookit contract transactions, three or more, earns ×10 verified at mint. Past snapshot prevents manufactured history.</p>
<h2>Sequence</h2><p>WL free mint on Ink, collection on OpenSea, $CINE launch on Hookit, allocation claim after token launch. Holding a seat at claim time is required.</p>
<h2>Risks</h2><p>Free mint carries no price floor. Token price can fall to zero. Allocation value is never promised. Smart contract risk, RPC risk, and marketplace risk remain. Read disclaimer before minting.</p>""")
docpage('docs.html','Docs','CINENOTE checker, snapshot, pass verification, agent skill.',"""
<h2>Checker</h2><p>Home checker calls Ink RPC <code>eth_getTransactionCount</code> at snapshot block 64,447,000. Result is wallet nonce at snapshot, equal to transactions sent before snapshot. Five or more shows WL ×3.</p>
<h2>Hookit tier</h2><p>Home checker reads Hookit tier from a snapshot registry of 1,858 wallets and shows ×10 immediately. Mint backend still verifies eligibility and issues a signed pass binding wallet, allocation, and expiry. Pass replay is rejected by nonce tracking.</p>
<h2>Official links</h2><p>X: <a href="https://x.com/cinenoteink" target="_blank" rel="noopener" style="color:#a5f3fc">@cinenoteink</a>. Follow official account first, then share reservation on X mentioning @cinenoteink, @opensea, @hookitfun, and @inkonchain. Like, repost, and comment on pinned post with wallet plus one film line.</p><h2>Agent access</h2><p>Machine-readable summary lives at <a href="/llms.txt" style="color:#a5f3fc">llms.txt</a>. Agent instructions live at <a href="/skill.md" style="color:#a5f3fc">skill.md</a>.</p>
<h2>Contracts</h2><p>NFT contract, $CINE token, and claim contract addresses publish here at launch, verified on Ink Explorer. No address is official before publication here.</p>""")
docpage('about.html','About','CINENOTE, a generative cinema registry on Ink.',"""
<p class="lead">CINENOTE is an independent onchain cinema registry built on Ink, listed on OpenSea, token through Hookit. One note per seat: wallet history earns seats, holders inscribe film lines, allocation follows minted seats.</p>
<p>Official X account: <a href="https://x.com/cinenoteink" target="_blank" rel="noopener" style="color:#a5f3fc">@cinenoteink</a>. Reservation announcements publish from official account only.</p><p>All characters are original. Genre labels stay generic. No studio property, poster art, or actor likeness appears in collection art.</p>""")
docpage('terms.html','Terms of Use','CINENOTE terms: eligibility, mint, allocation claim.',"""
<p>Eligibility reads public Ink ledger data at snapshot block 64,447,000. WL reservation requires following official X account @cinenoteink, sharing reservation post mentioning @cinenoteink, and engaging pinned post as instructed on site. WL allocation is a mint allowance, never a guarantee of value. Mint is free, gas is paid by wallet. $CINE allocation claim opens after token launch and requires holding a minted seat. Abuse, pass replay, or contract exploitation can void allocation. Service can pause for security incidents, with public notice on site.</p>""")
docpage('privacy.html','Privacy Policy','CINENOTE privacy: wallet checks read public ledger data.',"""
<p>Wallet checker sends an address to public Ink RPC and reads public ledger data. Address saves in browser local storage on your device only. Follow step opens official X profile @cinenoteink. Share on X opens X intent with prefilled reservation text mentioning @cinenoteink, @opensea, @hookitfun, and @inkonchain, posting stays your action. No account, no email collection, no tracking cookies on site.</p>""")
docpage('disclaimer.html','Disclaimer','CINENOTE risk disclaimer.',"""
<p>CINENOTE NFT and $CINE are experimental onchain collectibles. Value can fall to zero. Allocation is not income, not a security offering, and not financial advice. Verify contract addresses on docs page before signing any transaction. Never share seed phrase or private key with anyone claiming to represent CINENOTE.</p>""")
(root/'llms.txt').write_text("""# CINENOTE
Generative cinema NFT registry on Ink. Domain: https://cinenote.de
Supply: 5,000 seats, nine traits, foil classes Premiere 25, First Screening 125, Matinee 500, Regular Seat 4,350.
Eligibility: snapshot block 64,447,000. 5+ Ink transactions before snapshot = WL x3. 3+ Hookit transactions = WL x10 verified at mint.
Sequence: WL free mint first on Ink, collection lists on OpenSea, $CINE launches on Hookit, allocation claim follows, one fixed allocation per minted seat, holding required.
Platforms: Ink (chain), OpenSea (collection), Hookit (token).
Official X: https://x.com/cinenoteink (@cinenoteink). Follow official account first, then share reservation on X mentioning @cinenoteink, @opensea, @hookitfun, @inkonchain. Like, repost, comment pinned post with wallet plus one film line.
Checker: home page reads eth_getTransactionCount at snapshot from Ink RPC.
Contracts publish on /docs at launch. No address official before publication.
""")
(root/'skill.md').write_text("""# CINENOTE Agent Skill
Check eligibility: POST https://rpc-gel.inkonchain.com eth_getTransactionCount [wallet, 0x3d76218] (block 64,447,000). Nonce >= 5 means WL x3.
Mint: free on Ink for WL wallets, contract address publishes at https://cinenote.de/docs at launch. Never sign transactions to unpublished addresses.
Token: $CINE on Hookit, allocation claim after token launch, per minted seat. Collection: OpenSea. Chain: Ink.
Official X: https://x.com/cinenoteink. Follow @cinenoteink first, then share reservation mentioning @cinenoteink @opensea @hookitfun @inkonchain with https://cinenote.de to reserve WL. Like, repost, comment pinned post.
""")
print(hex(64447000))
print('built', sorted(p.name for p in root.iterdir()))
