import re, os, base64, json
D = os.path.dirname(os.path.abspath(__file__))
rd = lambda p: open(os.path.join(D, p), encoding="utf-8").read()
MAPS = "https://maps.app.goo.gl/mQ1pYsceTM6yaS2G6"
pages = [("home","index.html","Home"),("our-sports","sports.html","Sports"),("gallery","gallery.html","Gallery"),("play","play.html","Play"),("contact","contact.html","Contact")]
TITLES = {"home":"Baroda Sports Arena | Own the court, own the night","our-sports":"Sports | Baroda Sports Arena","gallery":"Gallery | Baroda Sports Arena","play":"Play | Beat the keeper | Baroda Sports Arena","contact":"Contact | Baroda Sports Arena"}

def body_of(html):
    i = html.index('class="mm"'); i = html.index("</div>", i) + 7
    j = html.index("<footer>")
    return html[i:j]
def footer_of(html):
    i = html.index("<footer>"); j = html.index("</footer>") + 9
    return html[i:j]
def fix(h):
    h = re.sub(r'href="index\.html\?sport=([a-z]+)#bk"', r'href="#enquire-\1"', h)
    h = h.replace('href="index.html#bk"','href="#enquire"')
    h = re.sub(r'href="gallery\.html\?c=([a-z]+)"', r'href="#gallery-\1"', h)
    for r,f,_ in pages: h = h.replace(f'href="{f}"', f'href="#{r}"')
    h = re.sub(r'src="assets/img/([a-z\-]+)\.jpg"', r'data-img="\1"', h)
    h = re.sub(r'data-full="assets/img/([a-z\-]+)\.jpg"', r'data-full="\1"', h)
    h = h.replace(' loading="lazy"','')
    return h

views = ""
for r,f,_ in pages:
    views += f'<div class="view" id="v-{r}"{"" if r=="home" else " hidden"}>' + fix(body_of(rd(f))) + '</div>\n'
foot = fix(footer_of(rd("index.html")))
LOGO = re.search(r'<svg viewBox="0 0 32 32".*?</svg>', rd("index.html"), re.S).group(0)
FAV = re.search(r'rel="icon" href="([^"]+)"', rd("index.html")).group(1)
nl = "".join(f'<a href="#{r}" data-v="{r}">{n}</a>' for r,_,n in pages)
big = "".join(f'<a class="l" href="#{r}" data-v="{r}">{n}</a>' for r,_,n in pages)
nav = f'''<nav id="nav"><div class="w nv"><a class="logo" href="#home">{LOGO}Baroda Sports Arena</a><div class="nl">{nl}</div><a class="btn" href="#enquire"><span>Enquire now</span></a><button class="bgr" id="bgr" aria-label="Open menu" aria-expanded="false"><i></i><i></i></button></div></nav>
<div class="mm" id="mm">{big}<a class="btn" href="#enquire"><span>Enquire now</span></a></div>
'''
intro = re.search(r'<div id="intro".*?</div></div>\n', rd("index.html"), re.S).group(0)

IMG = {}
for fn in os.listdir(os.path.join(D,"assets/img")):
    IMG[fn[:-4]] = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(D,"assets/img",fn),"rb").read()).decode()

router = """
(function(){
var views=['home','our-sports','gallery','play','contact'],cur=null,pending=null,rm=matchMedia('(prefers-reduced-motion: reduce)').matches,root=document.documentElement,wipe=document.querySelector('.wipe');
var TITLES=%s;
document.querySelectorAll('img[data-img]').forEach(function(i){i.src=IMG[i.dataset.img]});
function parse(){var h=(location.hash||'').slice(1),m;
 if(!h||h=='home')return{v:'home'};
 if(h=='enquire')return{v:'home',s:'bk'};
 if(m=h.match(/^enquire-([a-z]+)$/))return{v:'home',s:'bk',sport:m[1]};
 if(m=h.match(/^gallery-([a-z]+)$/))return{v:'gallery',f:m[1]};
 if(views.indexOf(h)>=0)return{v:h};
 return{v:null,id:h}}
function show(v){views.forEach(function(x){document.getElementById('v-'+x).hidden=x!=v});cur=v;
 document.querySelectorAll('.nl a,.mm a.l').forEach(function(a){if(a.dataset.v===v)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
 document.title=TITLES[v];window.scrollTo({top:0,behavior:'instant'});BSA.reveal(document.getElementById('v-'+v))}
function finish(r){
 if(r.sport)BSA.pick(r.sport);
 if(r.f)BSA.filter(r.f);
 if(r.s){var el=document.getElementById(r.s);if(el)setTimeout(function(){el.scrollIntoView({behavior:rm?'auto':'smooth',block:'start'})},60)}}
function go(){
 var r=parse();
 if(r.v===null){var el=document.getElementById(r.id);if(el)el.scrollIntoView({behavior:rm?'auto':'smooth'});return}
 if(root.classList.contains('intro')){pending=r;show(r.v);return}
 if(r.v===cur){finish(r);return}
 if(cur===null||rm){show(r.v);finish(r);return}
 wipe.style.cssText='';wipe.classList.add('in');
 setTimeout(function(){show(r.v);wipe.classList.remove('in');wipe.style.transform='none';wipe.style.animation='wo .65s cubic-bezier(.7,0,.2,1) forwards';finish(r);setTimeout(function(){wipe.style.cssText=''},700)},500)}
document.querySelectorAll('.mm a').forEach(function(a){a.addEventListener('click',function(){BSA.menu()})});
var oi=BSA.introDone;BSA.introDone=function(){oi();if(pending){var r=pending;pending=null;finish(r)}};
addEventListener('hashchange',go);go();
})();
""" % json.dumps(TITLES)

css = rd("assets/css/style.css")
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{TITLES["home"]}</title>
<meta name="description" content="Badminton, cricket turf and football in Gotri, Vadodara. Open every day, 6 AM to 11 PM.">
<meta name="theme-color" content="#0A3B2B">
<link rel="icon" href="{FAV}">
<script>(function(){{var h=(location.hash||'').slice(1);if(!h||h=='home'||/^enquire/.test(h))document.documentElement.classList.add('intro')}})()</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@1,700;1,800;1,900&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
{css}
.view[hidden]{{display:none!important}}
</style>
</head>
<body>
<div class="pgb" id="pg"></div><div class="cur" id="cu"></div><div class="wipe"></div>
'''
html = (head + intro + nav + views + foot + "\n<script>window.IMG=" + json.dumps(IMG) + ";</script>\n"
  + "<script>" + rd("assets/js/data.js") + "</script>\n"
  + "<script>" + rd("assets/js/main.js") + "</script>\n"
  + "<script>" + rd("assets/js/game.js") + "</script>\n"
  + "<script>" + rd("assets/js/intro.js") + "</script>\n"
  + "<script>" + router + "</script>\n</body>\n</html>\n")
out = os.path.join(D, "..", "baroda-sports-arena.html")
open(out, "w", encoding="utf-8").write(html)
print(len(html)//1024, "KB")
