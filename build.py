import json, os
OUT = os.path.dirname(os.path.abspath(__file__))
MAPS = "https://maps.app.goo.gl/mQ1pYsceTM6yaS2G6"
WA = "917069636369"
SPORTS = [
 dict(id="badminton", name="Badminton", type="Racquet sport", desc="Fast rallies on a well-lit court, whether you are warming up or playing for points.", format="Singles or doubles", best="Casual rallies, friendly matches, skill drills", kit="Racquet, shuttles, court shoes", bg="#0A3B2B", fg="#fff", imgs=["badminton-hall","badminton-courts"]),
 dict(id="cricket", name="Cricket turf", type="Team sport", desc="A maintained turf for nets, box cricket and weekend games with your team.", format="Team games, usually small sides", best="Box cricket, net practice, weekend matches", kit="Bat, balls, team kit", bg="#D6F03C", fg="#0C1512", imgs=["turf-fence","turf-stripes"]),
 dict(id="football", name="Football", type="Team sport", desc="Space for small-sided games, team practice and relaxed kickabouts.", format="Small-sided teams", best="Team practice, friendly games, group sessions", kit="Turf shoes, shin guards, water", bg="#0C1512", fg="#fff", imgs=["turf-goal","turf-stripes"]),
]
GALLERY = [
 ("badminton-hall","badminton","Badminton","Indoor badminton hall with a blue arched roof and green courts","Indoor hall"),
 ("arena-entrance-day","arena","The arena","Baroda Sports Arena entrance signage in daylight","Main entrance"),
 ("turf-goal","turf","Turf","Green turf with goal post beside the arched hall","Turf field"),
 ("badminton-courts","badminton","Badminton","Several badminton courts under a floodlit arched roof","Multiple courts"),
 ("arena-entrance-dusk","arena","The arena","Baroda Sports Arena sign lit up at dusk","Evening glow"),
 ("turf-stripes","turf","Turf","Sunlit striped turf with a goal post","Sunlit turf"),
 ("badminton-court-closeup","badminton","Badminton","Close view of a badminton court with umpire chairs","Court close-up"),
 ("turf-fence","turf","Turf","Turf field with fencing and a goal","Fenced turf"),
]
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><circle cx="16" cy="16" r="15" fill="#D6F03C"/><path d="M5 12c8 2 14 2 22 0M5 20c8-2 14-2 22 0" fill="none" stroke="#0A3B2B" stroke-width="2.4"/></svg>'
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ccircle cx='16' cy='16' r='15' fill='%23D6F03C'/%3E%3Cpath d='M5 12c8 2 14 2 22 0M5 20c8-2 14-2 22 0' fill='none' stroke='%230A3B2B' stroke-width='2.4'/%3E%3C/svg%3E"
PAGES = [("index.html","Home"),("sports.html","Sports"),("gallery.html","Gallery"),("play.html","Play"),("contact.html","Contact")]

def head(title, desc, intro=False, img="arena-entrance-day"):
    flag = "if(!sessionStorage.getItem('bsa_intro')&&!/nointro/.test(location.search)){d.classList.add('intro')}" if intro else "sessionStorage.setItem('bsa_intro','1')"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0A3B2B">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/{img}.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="{FAV}">
<script>(function(){{var d=document.documentElement;try{{if(sessionStorage.getItem('bsa_pt')){{d.classList.add('pt');sessionStorage.removeItem('bsa_pt')}}{flag}}}catch(e){{}}}})()</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@1,700;1,800;1,900&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
<div class="pgb" id="pg"></div><div class="cur" id="cu"></div><div class="wipe"></div>
"""

def nav(cur):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{n}</a>' for h,n in PAGES)
    big = "".join(f'<a class="l" href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{n}</a>' for h,n in PAGES)
    cta = "#bk" if cur=="index.html" else "index.html#bk"
    return f"""<nav id="nav"><div class="w nv">
<a class="logo" href="index.html">{LOGO}Baroda Sports Arena</a>
<div class="nl">{links}</div>
<a class="btn" href="{cta}"><span>Enquire now</span></a>
<button class="bgr" id="bgr" aria-label="Open menu" aria-expanded="false"><i></i><i></i></button>
</div></nav>
<div class="mm" id="mm">{big}<a class="btn" href="{cta}"><span>Enquire now</span></a></div>
"""

def footer():
    ql = "".join(f'<a href="{h}">{n}</a>' for h,n in PAGES)
    return f"""<footer><div class="w"><div class="fg">
<div><a class="logo" href="index.html">{LOGO}Baroda Sports Arena</a><p>Badminton, cricket turf and football in Gotri, Vadodara. Open every day, 6 AM to 11 PM.</p></div>
<div><h4>Explore</h4>{ql}</div>
<div><h4>Find us</h4><a href="{MAPS}" target="_blank" rel="noopener">Sevasi TP 3 Rd, Chandramauleshwar Nagar, Gotri, Vadodara, Gujarat 391101</a><a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp: +91 70696 36369</a><a href="{MAPS}" target="_blank" rel="noopener">Open in Maps</a></div>
</div><div class="fb"><span>&copy; Baroda Sports Arena</span><span>Play hard. Play late.</span></div></div></footer>
"""

def tail(scripts):
    return "\n".join(f'<script src="assets/js/{s}"></script>' for s in ["data.js","main.js"]+scripts) + "\n</body>\n</html>\n"

def page_head(crumb, h1a, h1b, lede):
    return f"""<header class="ph"><div class="bm l"></div><div class="bm r"></div>
<div class="w"><p class="crumb">{crumb}</p><h1><span><b>{h1a}</b></span><span><b>{h1b}</b></span></h1><p class="l">{lede}</p></div></header>
"""

INTRO = """<div id="intro" aria-hidden="true"><canvas id="ic"></canvas><div id="ititle"><div class="ik">Gotri, Vadodara</div><span class="in1">Baroda</span><span class="in2">Sports Arena</span><div class="il"></div></div></div>
"""

PLANNER = """<form class="book" id="bk" onsubmit="return false" aria-label="Plan your slot">
<h2>Plan your slot</h2>
<span class="lbl">Sport</span><div class="chips" id="cs"></div>
<label class="lbl" for="dt">Date</label><input type="date" id="dt">
<span class="lbl">Start time</span><div class="slots" id="sl"></div>
<span class="lbl">Duration <em>(optional)</em></span><div class="chips" id="du"></div>
<div class="two"><div><label class="lbl" for="pl">Players</label><select id="pl"></select></div><div><label class="lbl" for="nm">Your name</label><input type="text" id="nm" placeholder="Optional" autocomplete="name"></div></div>
<div class="sum" id="sm" aria-live="polite"></div>
<div class="acts"><a class="btn dk dis" id="wa" href="#" target="_blank" rel="noopener" aria-disabled="true"><span>Enquire on WhatsApp</span></a><button class="btn dis" id="cp" type="button" disabled><span>Copy message</span></button></div>
<p class="note">Opens WhatsApp with your enquiry ready to send. The arena confirms availability.</p>
</form>"""

def write(name, html):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(html)

# data.js
open(os.path.join(OUT,"assets/js/data.js"),"w").write("window.SPORTS="+json.dumps(SPORTS)+";\n")

# ---------- index ----------
gp = "".join(f'<a href="gallery.html?c={c}"><img src="assets/img/{f}.jpg" alt="{alt}" loading="lazy"></a>' for f,c,t,alt,cap in [GALLERY[0],GALLERY[2],GALLERY[1],GALLERY[3]])
home = head("Baroda Sports Arena | Own the court, own the night","Badminton, cricket turf and football in Gotri, Vadodara. Open every day, 6 AM to 11 PM. Enquire for a court on WhatsApp.",True) + INTRO + nav("index.html") + f"""<header class="hero" id="top">
<svg class="ln" viewBox="0 0 400 240" aria-hidden="true"><rect x="20" y="20" width="360" height="200"/><path d="M200 20V220"/><circle cx="200" cy="120" r="42"/><path d="M20 70H80V170H20M380 70H320V170H380"/></svg>
<div class="bm l"></div><div class="bm r"></div><div class="wm" aria-hidden="true">BSA</div>
<div class="ball" aria-hidden="true"></div>
<div class="w hg">
<div><h1><span><b>Claim the court.</b></span><span><b>Own the night.</b></span></h1>
<p class="lede">Three sports under one roof in Gotri, Vadodara. Well-lit courts, open every day from 6 AM to 11 PM.</p>
<div class="chp"><span>Open 6 AM to 11 PM</span><span>4.4 rating, 289 reviews</span><span>Well-lit courts</span></div></div>
{PLANNER}
</div>
</header>
<div class="board"><div class="w bg4">
<div class="stat"><div class="dg" data-n="3"></div><small>sports under one roof</small></div>
<div class="stat"><div class="dg" data-n="17"></div><small>hours open, daily</small></div>
<div class="stat"><div class="dg" data-n="4.4" data-d="1"></div><small>average rating</small></div>
<div class="stat"><div class="dg" data-n="289"></div><small>player reviews</small></div>
</div></div>
<div class="band" aria-hidden="true"><div id="bn"></div></div>
<section id="sports"><div class="w">
<h2 class="t">Pick your game</h2>
<p class="sub">Tap a panel to open it and see how each sport is played at the arena.</p>
<div class="ps" id="ps"></div>
<p class="pn">Formats and kit are suggestions. Rules and availability are set by the venue, so confirm when you enquire.</p>
<a class="btn more" href="sports.html"><span>Explore all sports</span></a>
</div></section>
<section id="gal" style="padding-top:0"><div class="w">
<h2 class="t">Inside the arena</h2>
<p class="sub">A look at the courts, the turf and the entrance.</p>
<div class="gp">{gp}</div>
<a class="btn more" href="gallery.html"><span>View the gallery</span></a>
</div></section>
<section class="how" id="how"><div class="w">
<h2 class="t">Three steps to game time</h2>
<div class="steps" id="st">
<div class="step"><b>1</b><h3>Choose your sport</h3><p>Pick the game, date and start time in the planner at the top.</p></div>
<div class="step"><b>2</b><h3>Send your request</h3><p>Send your enquiry to the arena on WhatsApp. Pre-booking is recommended.</p></div>
<div class="step"><b>3</b><h3>Show up and play</h3><p>Park, change, and walk straight onto the court.</p></div>
</div></div></section>
<section id="arena"><div class="w">
<h2 class="t">Built for the long session</h2>
<p class="sub">Players come back for the upkeep, the lighting and the range of sports.</p>
<div class="am">
<div class="a"><h3>Well-lit courts</h3><p>Even lighting for late evening games.</p></div>
<div class="a"><h3>Clean and maintained</h3><p>Courts and turf kept in play-ready shape.</p></div>
<div class="a"><h3>Changing rooms</h3><p>Changing rooms and restrooms on site.</p></div>
<div class="a"><h3>Visitor parking</h3><p>Space to park for teams and families.</p></div>
</div></div></section>
<section class="visit"><div class="w vg">
<div><h2 class="t">Your court is <em>waiting</em></h2><p class="sub">Find the arena on the map, then enquire for your slot.</p>
<div class="vb"><a class="btn" href="{MAPS}" target="_blank" rel="noopener"><span>Open in Maps</span></a><a class="btn dk" href="contact.html"><span>Contact details</span></a></div></div>
<dl><div><dt>Address</dt><dd>Sevasi TP 3 Rd, Chandramauleshwar Nagar, Gotri, Vadodara, Gujarat 391101</dd></div>
<div><dt>Hours</dt><dd>Every day, 6:00 AM to 11:00 PM</dd></div>
<div><dt>WhatsApp</dt><dd><a href="https://wa.me/{WA}" target="_blank" rel="noopener">+91 70696 36369</a></dd></div></dl>
</div></section>
""" + footer() + tail(["intro.js"])
write("index.html", home)

# ---------- sports ----------
secs = ""
for i,s in enumerate(SPORTS):
    secs += f"""<section class="sx" id="{s['id']}"><div class="w sg2">
<div class="stxt"><span class="no">0{i+1}</span><h2 class="t">{s['name']}</h2><p>{s['desc']}</p>
<div class="dt"><div><b>Type</b><span>{s['type']}</span></div><div><b>Format</b><span>{s['format']}</span></div><div><b>Best for</b><span>{s['best']}</span></div><div><b>Suggested kit</b><span>{s['kit']}</span></div></div>
<a class="btn" href="index.html?sport={s['id']}#bk"><span>Enquire for {s['name']}</span></a></div>
<div class="sph"><div class="m" data-par><img src="assets/img/{s['imgs'][0]}.jpg" alt="{s['name']} at Baroda Sports Arena" loading="lazy"></div><div class="s"><img src="assets/img/{s['imgs'][1]}.jpg" alt="{s['name']} detail" loading="lazy"></div></div>
</div></section>
"""
sports = head("Sports | Baroda Sports Arena","Badminton, cricket turf and football at Baroda Sports Arena, Gotri, Vadodara. See formats, what to bring and enquire on WhatsApp.",False,"badminton-hall") + nav("sports.html") + page_head("Home / Sports","Pick your","game","Three sports on well-lit, maintained surfaces. Formats and kit are suggestions, and the arena confirms rules and availability.") + secs + """<section class="visit"><div class="w vg"><div><h2 class="t">Ready to <em>play</em>?</h2><p class="sub">Choose a sport, date and time, and send your enquiry straight to the arena.</p><a class="btn" href="index.html#bk"><span>Enquire now</span></a></div><dl><div><dt>Hours</dt><dd>Every day, 6:00 AM to 11:00 PM</dd></div></dl></div></section>
""" + footer() + tail([])
write("sports.html", sports)

# ---------- gallery ----------
gi = "".join(f'<figure class="gi" data-c="{c}" data-full="assets/img/{f}.jpg" data-t="{t}" data-d="{cap}"><img src="assets/img/{f}.jpg" alt="{alt}" loading="lazy"><figcaption><b>{t}</b>{cap}</figcaption></figure>' for f,c,t,alt,cap in GALLERY)
gallery = head("Gallery | Baroda Sports Arena","Photos of the badminton courts, turf and entrance at Baroda Sports Arena in Gotri, Vadodara.",False,"arena-entrance-dusk") + nav("gallery.html") + page_head("Home / Gallery","Inside the","arena","Courts, turf and the entrance. Filter by what you want to see.") + """<section><div class="w">
<div class="gf" id="gf" role="group" aria-label="Filter photos"><button data-c="all" aria-pressed="true"><span>All</span></button><button data-c="badminton" aria-pressed="false"><span>Badminton</span></button><button data-c="turf" aria-pressed="false"><span>Turf</span></button><button data-c="arena" aria-pressed="false"><span>The arena</span></button></div>
<p class="gc" id="gc"></p>
<div class="gg" id="gg">""" + gi + """</div>
<p class="pn">Turf photos cover the football and cricket area. Send more photos to add them here.</p>
</div></section>
<div class="lb" id="lb" role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">&times;</button><button class="pv" aria-label="Previous">&lsaquo;</button><img id="lbi" alt=""><p id="lbc"></p><button class="nx" aria-label="Next">&rsaquo;</button></div>
""" + footer() + tail([])
write("gallery.html", gallery)

# ---------- play ----------
play = head("Play | Beat the keeper | Baroda Sports Arena","A quick penalty game from Baroda Sports Arena. Five shots, can you beat the keeper?",False) + nav("play.html") + page_head("Home / Play","Beat the","keeper","Five penalties. Lock the aim for direction, then for height, and stay inside the posts.") + """<section class="gm"><div class="w">
<div class="gwrap">
<div class="hud"><span>Shot <b id="gRound">0</b> of 5</span><span class="dots" id="gDots"></span><span>Score <b id="gScore">0</b></span><span>Best <b id="gBest">0</b></span></div>
<div class="stg" id="gS"><div class="goal"></div><div class="gl"></div><div class="psp"></div>
<div class="kp" id="gK"><b></b></div><div class="xh" id="gX"></div><div class="bl" id="gB"></div><div class="gres" id="gR"></div>
<div class="gov on" id="gOv"><div><h3 id="gOvT">Ready to take a penalty?</h3><p id="gOvP">Time your taps, beat the keeper and score as many as you can out of five.</p><div class="gbs"><button class="btn" id="gOvB" type="button"><span>Start</span></button><a class="btn dk" id="gOvA" href="index.html#bk" hidden><span>Enquire for a court</span></a></div></div></div>
</div>
<div id="gW" style="text-align:center;margin-top:1.3rem" hidden><button class="btn" id="gBtn" type="button" disabled><span id="gTxt">Lock direction</span></button></div>
<p class="ghint">Tap the pitch, press the button, or use the space bar to lock the aim.</p>
</div></div></section>
""" + footer() + tail(["game.js"])
write("play.html", play)

# ---------- contact ----------
contact = head("Contact | Baroda Sports Arena","Address, opening hours, WhatsApp and map for Baroda Sports Arena in Gotri, Vadodara.",False) + nav("contact.html") + page_head("Home / Contact","Visit the","arena","Find us in Gotri, check the hours, or message us on WhatsApp.") + f"""<section><div class="w cg2">
<div class="ci"><dl>
<div><dt>Address</dt><dd>Sevasi TP 3 Rd, Chandramauleshwar Nagar, Gotri, Vadodara, Gujarat 391101</dd></div>
<div><dt>Hours</dt><dd>Every day, 6:00 AM to 11:00 PM</dd></div>
<div><dt>WhatsApp</dt><dd><a href="https://wa.me/{WA}" target="_blank" rel="noopener">+91 70696 36369</a></dd></div>
<div><dt>Sports</dt><dd>Badminton, cricket turf, football</dd></div>
<div><dt>Facilities</dt><dd>Well-lit courts, visitor parking, changing rooms and restrooms</dd></div>
</dl><p style="margin:1.6rem 0 0"><a class="btn" href="index.html#bk"><span>Plan your slot</span></a></p></div>
<a class="mp" href="{MAPS}" target="_blank" rel="noopener"><div><i></i><b>Open in Google Maps</b><span>Baroda Sports Arena, Gotri</span></div></a>
</div></section>
""" + footer() + tail([])
write("contact.html", contact)

# ---------- 404 ----------
nf = head("Page not found | Baroda Sports Arena","Page not found.",False) + nav("") + page_head("Error 404","Out of","bounds","That page does not exist. Head back to the arena.") + """<section><div class="w"><a class="btn" href="index.html"><span>Back to home</span></a></div></section>
""" + footer() + tail([])
write("404.html", nf)
open(os.path.join(OUT,".nojekyll"),"w").write("")
print("built")
