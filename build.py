"""Builds the website. Write a story in articles/, then run: python3 build.py   (add --live for the public version)"""
import csv,re,os,sys,shutil,glob,html,json,markdown,cv2,datetime,email.utils
from urllib.parse import quote
LIVE='--live' in sys.argv;URL='https://travertinejournal.com/';OUT='public'
SHORT='bh_stoAhSjI'
MAIL=''        # the sign-up form address from the email service; while empty, the live site shows YouTube in place of the form
EMAIL=''       # the public contact address; while empty, the live Contact page points to YouTube
MAIL_FIELD='subscriber[email]'
YT='https://www.youtube.com/@thetravertinejournal'
SEC=dict(materials=('Materials','Stone, wood, metal and fabric, and how to choose them well.'),rooms=('Rooms','Ideas for living rooms, dining rooms, kitchens and quiet corners.'),style=('Style','Quiet luxury, modern classic and the details behind each look.'),light=('Colour & Light','Palettes, lamps and the layers of light that change a room.'),hotels=('Hotels & Travel','Beautiful interiors from around the world, and ideas to bring home.'),watch=('Watch','Slow walks through beautiful rooms, with ideas for your own.'))
SRC=dict(cover=8,**{'dr-walnut-closet':256,'ad-teal-lounge':253,'ad-peacock-lounge':254,'ad-deco-corridor':255,'ht-marble-rose':239,'ht-marble-stair':240,'ht-crystal-stair':241,'ht-long-lounge':242,'ht-dome-lobby':243,'ht-moorish-arches':244,'ht-palm-lobby':245,'ht-mirror-ceiling':246,'ht-damask-suite':247,'ht-riad-suite':248,'ht-tufted-suite':249,'ht-window-suite':250,'ht-mosaic-spa':251,'ht-stone-pool':252,'en-grand-stair':219,'en-marble-hall':220,'en-travertine-arcade':221,'en-checker-stair':222,'en-glass-chandelier':223,'en-glass-stair':224,'en-grey-panels':225,'en-spiral':226,'en-onyx-inlay':227,'en-checker-console':228,'en-curved-oak':229,'en-arched-door':230,'en-sunlit-arches':231,'en-marble-arches':232,'en-mint-corridor':233,'en-white-arcade':234,'en-stone-arcade':235,'en-panelled-gallery':236,'en-palace-gallery':237,'en-flowers-door':238,'tv-colosseum-gold':210,'tv-colosseum-arches':211,'tv-colosseum-detail':212,'tv-colonnade':213,'tv-pamukkale':214,'tv-pamukkale-pools':215,'tv-terrace-texture':216,'tv-stone-bath':217,'tv-stone-block':218,'lv-sea-villa':185,'lv-oak-slats-fire':186,'lv-cream-fireplace':187,'lv-marble-floor':188,'lv-stair-fire':189,'lv-ornate-mantel':190,'lv-pink-sofa':191,'lv-chesterfield':192,'lv-walnut-wall':193,'lv-candles':194,'lv-gilded-salon':195,'lv-crystal-flowers':196,'lv-red-velvet':197,'lv-classic-salon':198,'lv-forest-view':199,'lv-gallery':200,'lv-onyx-wall':201,'lv-globe-pendants':202,'lv-sheer-height':203,'lv-jungle-window':204,'lv-paris':205,'lv-organic':206,'lv-boucle':207,'lv-chevron-marble':208,'lv-library':209,'bd-ring-chandelier':155,'bd-sunburst':156,'bd-panelled-tufted':157,'bd-nailhead-linen':158,'bd-scalloped':159,'bd-grey-velvet':160,'bd-palace':161,'bd-french-drapes':162,'bd-gold-drapes':163,'bd-panel-marble':164,'bd-paris-mirror':165,'bd-paris-bust':166,'bd-herringbone':167,'bd-glass-fire':168,'bd-dark-glass':169,'bd-yellow-poster':170,'bd-tropical-net':171,'bd-modern-poster':172,'bd-japandi':173,'bd-sheer-canopy':174,'bd-green-velvet':175,'bd-emerald':176,'bd-hotel-wood':177,'bd-linen-sun':178,'bd-beach':179,'bd-yacht':180,'bd-sea-terrace':181,'bd-classic-curtains':182,'bd-moody-window':183,'bd-sculpted-wall':184,'bt-crystal-marble':120,'bt-tall-window-tub':121,'bt-blue-stone-plinth':122,'bt-orchid-corner':123,'bt-shutters-bay':124,'bt-marble-gallery':125,'bt-onyx-gold':126,'bt-gold-shower':127,'bt-walnut-gold':128,'bt-arches':129,'bt-black-vanity':130,'bt-black-stone-oak':131,'bt-long-vanity':132,'bt-moon-mirror':133,'bt-green-marble':134,'bt-hotel-walnut':135,'bt-rosso-marble':136,'bt-floating-vanity':137,'bt-papered-ceiling':138,'bt-floral-mosaic':139,'bt-copper-tub':140,'bt-gilded-mirror':141,'bt-city-tower':142,'bt-teak-city':143,'bt-night-view':144,'bt-arabescato-tub':145,'bt-calacatta-window':146,'bt-black-column':147,'bt-fluted-dark':148,'bt-classic-hotel':149,'bt-stone-basin':150,'bt-bay-windows':151,'bt-forest-cabin':152,'bt-arched-windows':153,'bt-marble-shower-tub':154,'lk-marble-gallery':95,'lk-classic-white':96,'lk-black-nook':97,'lk-black-orchids':98,'lk-fluted-oak':99,'lk-velvet-stools':100,'lk-forest-green':101,'lk-oak-range':102,'lk-maple-brass':103,'lk-warm-fluted':104,'lk-villa-curve':105,'lk-grey-brass':106,'lk-gold-island':107,'lk-black-waterfall':108,'lk-nero-marquina':109,'lk-ornate-cream':110,'lk-copper-stone':111,'lk-black-island-lounge':112,'lk-lanterns':113,'lk-oak-waterfall':114,'lk-two-tone':115,'lk-sage-chandelier':116,'lk-navy-gold':117,'lk-walnut-beams':118,'lk-gold-tap':119,'aqua-curved-sofa':74, 'aqua-villa-pool':94, 'aqua-bath-tiles':75, 'aqua-kitchen':76, 'aqua-study':77, 'aqua-living':78, 'aqua-velvet-lounge':79, 'aqua-heritage-hall':80, 'aqua-cushions':81, 'aqua-vanity':82, 'trend-library':83, 'trend-formal-dining':84, 'trend-checker-floor':85, 'trend-walnut-nook':86, 'trend-curved-sofa':87, 'trend-deep-sofa':88, 'trend-limewash':89, 'trend-sauna':90, 'trend-velvet-green':91, 'trend-red-dining':92, 'trend-hidden-kitchen':93,'xmas-velvet-tree':57,'velvet-bows':58,'white-fireplace-tree':59,'candle-living':60,'garland-mirror':61,'cream-gold-tree':62,'xmas-taupe-living':63,'gold-tree-window':64,'star-lanterns':65,'kitchen-tree':66,'fireside-reading':67,'bath-brass':68,'bath-small':69,'bath-black':70,'bath-niche':71,'bath-stone-moon':72,'bath-tub-niche':73,'marble-table':9,'stone-table':7,'oak-dining':27,'boucle-chairs':24,'marble-kitchen':32,'white-kitchen':28,'marble-round':6,'linen-room':49,'full-curtains':43,'layered-curtains':54,'living-lamps':45,'table-lamps':52,'wall-lights':40,'hidden-light':36,'hotel-lounge':15,'hotel-lobby':16,'quiet-corner':56,'evening-lounge':34,'lounge-above':18,'oak-living':23,'short':20,'island-orchids':33,'island-marble':50,'island-dining':12,'island-oak':55,'island-bronze':44,'dark-green-living':53,'black-dining':11,'dark-kitchen':38,'charcoal-living':5,'black-kitchen':35,'dining-walnut':4,'dining-oak-screen':47,'dining-doors':39,'dining-globes':13,'dining-slats':10,'open-plan-white':25,'open-plan-blue':1,'open-plan-walnut':3,'open-plan-glass':37,'open-plan-garden':31,'open-plan-kitchen':14,'rug-persian':2,'rug-arches':29,'rug-blue':41,'rug-lounge':17,'terracotta-living':48,'earth-mirror':51,'earth-forest':21,'earth-sage-kitchen':46,'earth-pouf':30,'curved-kitchen':42,'handmade-objects':22,'walnut-island':19,'fireplace-living':20,'room-kitchen':26})
CR={int(r['no']):r for r in csv.DictReader(open('/home/claude/photos/credits.csv' if os.path.exists('/home/claude/photos/credits.csv') else 'photo-credits.csv'))}
by=lambda k:f'<figcaption>Photo: <a href="{CR[SRC[k]]["link"]}">{CR[SRC[k]]["photographer"]}</a> / {"Pexels" if "pexels" in CR[SRC[k]]["link"] else "Unsplash"}</figcaption>'
HOME=json.load(open('home.json'))
ORDER=tuple(sorted(os.path.basename(f)[:-3] for f in glob.glob('articles/*.md')))
e=html.escape
def clean(t):  # public version: addresses without .html, and paths from the site root
    t=re.sub(r'(travertinejournal\.com(?:/|%2F)[a-z0-9-]+)\.html',r'\1',t)
    t=re.sub(r'href="([a-z0-9-]+)\.html(#[^"]*)?"',lambda m:f'href="/{"" if m[1]=="index" else m[1]}{m[2] or ""}"',t)
    return re.sub(r'(href|src)="((?:img|fonts)/[^"]+|style\.css|site\.js|feed\.xml)"',r'\1="/\2"',t)
slug=lambda t:re.sub('[^a-z0-9]+','-',html.unescape(t).lower().replace('é','e')).strip('-')
day=lambda a,f='%-d %B %Y':datetime.date.fromisoformat(a['date']).strftime(f)
def share(a):
    u=URL+a['url'];q=quote(u,safe='');t=quote(a['title'],safe='');m=quote(f"{URL}img/{a['cover']}.jpg",safe='')
    L=(('Pinterest',f'https://www.pinterest.com/pin/create/button/?url={q}&media={m}&description={t}'),('WhatsApp',f'https://wa.me/?text={t}%20{q}'),('Facebook',f'https://www.facebook.com/sharer/sharer.php?u={q}'),('X',f'https://twitter.com/intent/tweet?url={q}&text={t}'),('Email',f'mailto:?subject={t}&body={q}'))
    return '<div class="share"><span>Share this story</span>'+''.join(f'<a href="{e(h)}"'+('' if h[:4]=='mail' else ' target="_blank" rel="noopener"')+(' data-pin-custom="true"' if n=='Pinterest' else '')+f'>{n}</a>' for n,h in L)+f'<button type="button" data-copy="{u}">Copy link</button></div>'
def form(i):
    return f'<form class="sub" id="{i}" method="post" action="{e(MAIL)}"'+('' if MAIL else ' data-preview')+f'><label for="{i}-e">Your email address</label><div><input id="{i}-e" type="email" name="{MAIL_FIELD}" required autocomplete="email" placeholder="name@example.com"><button class="btn">Subscribe</button></div><p class="note" role="status">You can unsubscribe at any time. Read our <a href="privacy.html">Privacy Policy</a>.</p></form>'
def play(cls=''):
    return f'<div class="short {cls}"><a href="https://www.youtube.com/shorts/{SHORT}" data-yt="{SHORT}" data-title="How to Style a Luxurious Christmas Tree: Velvet and Gold">{im("v-velvet","Play the video: How to Style a Luxurious Christmas Tree: Velvet and Gold","9 / 16")}<span class="play" aria-hidden="true"></span><b>Velvet and gold</b></a></div>'
band=lambda:f'<section class="band" id="subscribe"><div class="wrap"><div><h2>Follow the journal</h2><p>Short films about beautiful rooms appear on our YouTube channel.</p></div><p><a class="btn" href="{YT}?sub_confirmation=1">Subscribe on YouTube</a></p></div></section>' if LIVE and not MAIL else f'<section class="band" id="subscribe"><div class="wrap"><div><h2>New stories in your inbox</h2><p>We will send you an email each time a new story appears in the journal.</p></div>{form("join")}</div></section>'
def size(k):h,w=cv2.imread(f'static/img/{k}.jpg').shape[:2];return w,h
def hero(a):
    k=a['cover'];f=f'static/img/hero-{k}.jpg'
    if not os.path.exists(f):
        from PIL import Image
        i=Image.open(f'static/img/{k}.jpg').convert('RGB');w,h=i.size;R=1.5
        px,py=(float(v.strip('%')) for v in a['pos'].split())
        nw,nh=(int(h*R),h) if w/h>R else (w,int(w/R));x=int((w-nw)*px/100);y=int((h-nh)*py/100)
        i.crop((x,y,x+nw,y+nh)).resize((1800,1200),Image.LANCZOS).save(f,quality=86,progressive=True)
    return 'hero-'+k
def im(k,alt,ar=None,pos=None,lazy=True,cls=''):
    w,h=size(k);s=(f'aspect-ratio:{ar};' if ar else '')+(f'object-position:{pos}' if pos else '')
    return f'<img src="img/{k}.jpg" width="{w}" height="{h}" alt="{e(alt)}"'+(f' style="{s}"' if s else '')+(' loading="lazy"' if lazy else ' fetchpriority="high"')+(f' class="{cls}"' if cls else '')+'>'
def load():
    A=[]
    for p in ORDER:
        h,b=open(f'articles/{p}.md').read().split('\n---\n',1);a=dict(l.split(': ',1) for l in h.splitlines());a['slug']=p
        b,_,tail=b.partition('\n%% ');X={}
        for blk in tail.split('\n%% '):
            hd,_,bd=blk.partition('\n');k,_,ti=hd.partition(' ');X[k]=(ti,[l for l in bd.strip().splitlines() if l.strip()])
        a['points']=X['points'][1];a['check']=X['checklist'];a['faq']=[[y.strip() for y in l.split(' | ',1)] for l in X['faq'][1]]
        a['mins']=max(1,round(len((b+tail).split())/220))
        V=[]
        def vid(m):
            i,kind,pk,t=m[1],m[2],m[3],m[4];u=f'https://www.youtube.com/shorts/{i}' if kind=='short' else f'https://www.youtube.com/watch?v={i}'
            V.append(f'<figure class="vid"><div class="short{" wide" if kind=="wide" else ""}"><a href="{u}" data-yt="{i}" data-title="{e(t)}">{im(pk,"Play the video: "+t,"9 / 16" if kind=="short" else "16 / 9")}<span class="play" aria-hidden="true"></span></a></div><figcaption>Watch: {e(t)}</figcaption></figure>');return f'VIDEO{len(V)-1}'
        b=re.sub(r'^@pin (\d+)$',lambda m:f'\n<figure class="pinembed"><a data-pin-do="embedPin" data-pin-lang="en" data-pin-width="large" href="https://www.pinterest.com/pin/{m[1]}/">View this photo on Pinterest</a></figure>\n',b,flags=re.M)
        b=re.sub(r'^@video (\S+) (short|wide) (\S+) (.+)$',vid,b,flags=re.M)
        x=markdown.markdown(b,extensions=['attr_list','sane_lists'])
        x=re.sub(r'<p>VIDEO(\d+)</p>',lambda m:V[int(m[1])],x)
        def fig(m):
            s=m[0];alt=re.search('alt="([^"]*)"',s)[1];k,ar=re.search('src="([^"]*)"',s)[1].split('|');return f'<figure class="{"tall" if ar=="4 / 5" else "wide"}">{im(k,html.unescape(alt),ar)}<a class="pin" data-pin-custom="true" target="_blank" rel="noopener" href="https://www.pinterest.com/pin/create/button/?url={quote(URL+p+".html",safe="")}&amp;media={quote(URL+"img/"+k+".jpg",safe="")}&amp;description={quote(html.unescape(alt),safe="")}" aria-label="Save this photo to Pinterest">Save to Pinterest</a>{by(k)}</figure>'
        a['html']=re.sub(r'<p><img [^>]*></p>',fig,re.sub(r'\((\S+?)\|(\d) / (\d)\)',r'(\1|\2 / \3)',x)) ;a['url']=p+'.html'
        a['html']=re.sub(r'<h2>(.*?)</h2>',lambda m:f'<h2 id="{slug(m[1])}">{m[1]}</h2>',a['html']);a['toc']=re.findall(r'<h2 id="([^"]+)">(.*?)</h2>',a['html']);A.append(a)
    return A
NAV='<a href="blog.html">Blog</a>'+''.join(f'<a href="{k}.html">{e(v[0])}</a>' for k,v in SEC.items())
def page(f,title,desc,body,og='cover',typ='website',ld=None):
    t=title if f=='index.html' else f'{title} | The Travertine Journal';u=URL+('' if f=='index.html' else f)
    nav=NAV.replace(f'<a href="{f}"',f'<a aria-current="page" href="{f}"')
    doc=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{e(t)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{e(desc)}">
{'' if LIVE else '<meta name="claude:search" content="Preview of The Travertine Journal, an online interior design magazine and blog. Read stories about marble, travertine, linen and beautiful rooms, browse by section and watch the video. Cream pages, serif headings and large photographs."><meta name="robots" content="noindex">'}
<link rel="canonical" href="{u}">
<meta property="og:type" content="{typ}"><meta property="og:site_name" content="The Travertine Journal"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{u}"><meta property="og:image" content="{URL}img/{og}.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="img/icon.png"><link rel="apple-touch-icon" href="img/icon.png">
<link rel="preload" href="fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="style.css"><link rel="alternate" type="application/rss+xml" title="The Travertine Journal" href="feed.xml">
{f'<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>' if ld else ''}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="logo" href="index.html"><img src="img/logo-dark.svg" width="1639" height="480" alt="The Travertine Journal, home"></a><nav aria-label="Sections">{nav}</nav></header>
<main id="main">
{body}
</main>
{'' if 'id="subscribe"' in body or f=='404.html' else band()}
<footer><div class="wrap"><img src="img/logo-light.svg" width="1600" height="1000" alt="The Travertine Journal"><p>Interior design, fine materials and beautiful homes.</p><nav aria-label="Footer"><a href="about.html">About</a><a href="contact.html">Contact</a><a href="privacy.html">Privacy Policy</a><a href="photo-credits.html">Photo Credits</a><a href="{YT}">YouTube</a></nav></div></footer>
<script src="site.js" defer></script>{'<script async defer src="https://assets.pinterest.com/js/pinit.js"></script>' if 'data-pin-do' in body else ''}
</body>
</html>'''
    if LIVE:doc=clean(doc)
    open(f'{OUT}/{f}','w').write(re.sub(r'\n\n+','\n',doc))
def card(k,sec,title,txt,alt,url=None,ar='3 / 2',pos=None,h='h3',meta=''):
    t=f'<a href="{url}">{e(title)}</a>' if url else e(title);i=im(k,alt,ar,pos)
    i=f'<a class="pic" href="{url}" tabindex="-1" aria-hidden="true">{i}</a>' if url else f'<div class="pic">{i}</div>'
    return f'<article class="card">{i}<p class="lab">{e(SEC[sec][0])}{meta}</p><{h}>{t}</{h}><p>{e(txt)}</p></article>'
ac=lambda a,img=None,alt=None,**k:card(img or a['cover'],a['section'],a['title'],a['excerpt'],alt or a['alt'],a['url'],meta=f"<span>{a['mins']} min read</span>",**k)
def main():
    shutil.rmtree(OUT,ignore_errors=True);shutil.copytree('static',OUT);A=sorted(load(),key=lambda a:a['date'],reverse=True);S={a['slug']:a for a in A};m=S['materials-that-make-a-home-feel-expensive'];hk,c,l=(S[k] for k in HOME['hero_new']);lat=lambda sec,n=0:[a for a in A if a['section']==sec][n];ho=lat('hotels');li=lat('light');qu=next(a for a in A if a['section']=='style' and a is not hk)
    mats=''.join(f'<a href="{m["url"]}#{i}">{im(k,n,"2 / 3",p)}<span>{n}</span></a>' for i,n,k,p in HOME['mats'])
    rooms=''.join(f'<a href="{S[s]["url"]}">{im(k,alt,"3 / 4",p)}<span>{n}</span></a>' for s,n,k,p,alt in HOME['rooms'])
    watch=f'<section class="dark"><div class="wrap watch">{play()}<div><p class="lab">Watch</p><h2>How to Style a Luxurious Christmas Tree: Velvet and Gold</h2><p>Five ways to style a Christmas tree that feels truly luxurious: velvet ribbon, two tones of bauble, lights deep in the branches, a dark wall and gifts wrapped to match.</p><p class="acts"><a class="btn" href="{YT}?sub_confirmation=1">Subscribe on YouTube</a><a href="https://www.youtube.com/shorts/{SHORT}">Watch it on YouTube</a></p></div></div></section>'
    page('index.html','The Travertine Journal: Interior Design, Materials and Beautiful Homes','Interior design ideas, fine materials and beautiful homes, with guides to marble, travertine, linen, lighting and rooms that feel calm and luxurious.',f'''<section class="cover">{im(hk['cover'],hk['alt'],pos=hk['pos'],lazy=False)}<div class="glass"><p class="lab">{SEC[hk['section']][0]}</p><h1><a href="{hk['url']}">{hk['title']}</a></h1><p>{hk['excerpt']}</p><a class="btn" href="{hk['url']}">Read the story</a></div></section>
<section class="wrap pad"><div class="head"><h2>New in the journal</h2><a href="blog.html">See every story</a></div><div class="duo"><div>{ac(c)}</div><div>{ac(l,ar="4 / 5",pos=l["pos"])}</div></div></section>
<section class="sand"><div class="wrap pad"><div class="head"><h2>The material library</h2><a href="materials.html">Explore materials</a></div><div class="mats">{mats}</div></div></section>
<section class="wrap pad duo rev"><div>{ac(ho,ar="4 / 5",pos=ho["pos"])}</div><div>{ac(li)}</div></section>
{watch}
<section class="wrap pad"><div class="head"><h2>Find ideas by room</h2></div><div class="rooms">{rooms}</div></section>
<section class="sand split"><div>{im(qu["cover"],qu["alt"],pos=qu["pos"])}</div><div><p class="lab">Style</p><h2><a href="{qu["url"]}">{e(qu["title"])}</a></h2><p>{e(qu["excerpt"])}</p><p><a href="{qu["url"]}">Read the story</a></p></div></section>''')
    for k,(n,d) in SEC.items():
        mine=[a for a in A if a['section']==k]
        if k=='watch':b=f'<section class="wrap intro"><h1>{n}</h1><p>{d}</p></section>'+watch
        else:
            g=''.join(ac(a,pos=a['pos'],h='h2') for a in mine)
            b=f'<section class="wrap intro"><h1>{e(n)}</h1><p>{d}</p></section><section class="wrap grid">{g}</section>'
            if k=='rooms':b=b.replace('<section class="wrap grid">',f'<section class="wrap rooms up">{re.sub(chr(39),"",rooms)}</section><section class="wrap grid">')
            if k=='materials':b=b.replace('<section class="wrap grid">',f'<section class="wrap mats up">{mats}</section><section class="wrap grid">')
        page(k+'.html',n,d,b)
    for a in A:
        seen=[]
        more=''.join(ac(x,pos=x['pos']) for x in ([y for y in A if y is not a and (y['section'] in(a['section'],a['also']) or y['also']==a['section'])]+[y for y in A if y is not a])[:99] if not (x['slug'] in seen or seen.append(x['slug'])) and len(seen)<3)
        ld={"@context":"https://schema.org","@type":"Article","headline":a['title'],"description":a['meta'],"image":f"{URL}img/{a['cover']}.jpg","mainEntityOfPage":URL+a['url'],"publisher":{"@type":"Organization","name":"The Travertine Journal","logo":URL+"img/icon.png"},"author":{"@type":"Organization","name":"The Travertine Journal"}}
        ld["datePublished"]=a['date'];ld=[ld,{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in a['faq']]}]
        toc=''.join('<li><a href="#%s">%s</a></li>'%(i,re.sub(r'^\d+\. ','',t)) for i,t in a['toc'])
        latest=''.join(f'<li><a href="{x["url"]}">{e(x["title"])}</a><span>{day(x)}</span></li>' for x in [y for y in A if y is not a][:4])
        page(a['url'],a['title'],a['meta'],f'''<article class="story"><header class="wrap"><p class="lab"><a href="{a['section']}.html">{e(SEC[a['section']][0])}</a></p><h1>{e(a['title'])}</h1></header><figure class="hero">{im(hero(a),a['alt'],lazy=False)}{by(a['cover'])}</figure>
<div class="wrap byline"><p><img src="img/icon.png" width="44" height="44" alt=""><span>By <b>The Travertine Journal</b></span><time datetime="{a['date']}">{day(a)}</time><span>{a['mins']} min read</span></p>{share(a)}</div>
<div class="wrap cols"><div class="read"><p class="ex">{e(a['excerpt'])}</p><section class="box take"><h2>Key takeaways</h2><ul>{''.join(f'<li>{e(x)}</li>' for x in a['points'])}</ul></section><div class="text">{a['html']}</div>
<section class="box check"><h2>{e(a['check'][0])}</h2><ul>{''.join(f'<li><label><input type="checkbox"> <span>{e(x)}</span></label></li>' for x in a['check'][1])}</ul></section>
<section class="faq"><h2>Questions readers ask</h2>{''.join(f'<details{" open" if n==0 else ""}><summary>{e(q)}</summary><p>{e(t)}</p></details>' for n,(q,t) in enumerate(a['faq']))}</section>
<div class="end">{share(a)}</div><section class="box who"><img src="img/icon.png" width="72" height="72" alt=""><div><p class="lab">Written by</p><h2>The Travertine Journal</h2><p>An online magazine about interior design, fine materials and beautiful homes. <a href="about.html">About the journal</a></p></div></section></div>
<aside><nav class="box toc" aria-label="In this article"><h2>In this article</h2><ol>{toc}</ol></nav><section class="box latest"><h2>Latest stories</h2><ul>{latest}</ul></section><section class="box film"><h2>Watch our latest Short</h2>{play("small")}<a class="btn" href="{YT}?sub_confirmation=1">Subscribe on YouTube</a></section></aside></div></article>
{band()}
<section class="wrap pad"><div class="head"><h2>Keep reading</h2><a href="blog.html">See every story</a></div><div class="grid two">{more}</div></section>''',a['cover'],'article',ld)
    posts=''.join(f'<article class="post"><a class="pic" href="{a["url"]}" tabindex="-1" aria-hidden="true">{im(a["cover"],a["alt"],"16 / 10",a["pos"])}</a><div><p class="lab">{e(SEC[a["section"]][0])}<span>{day(a)}</span><span>{a["mins"]} min read</span></p><h2><a href="{a["url"]}">{e(a["title"])}</a></h2><p>{e(a["excerpt"])}</p><a class="go" href="{a["url"]}" aria-label="Read the article: {e(a["title"])}">Read the article</a></div></article>' for a in A)
    page('blog.html','Interior Design Blog','Read The Travertine Journal blog for interior design ideas on marble, linen, lighting, luxury hotels and quiet luxury, with practical checklists for every room.',f'''<section class="wrap"><div class="panel">{im("walnut-island","Walnut kitchen island with a white stone top",pos="50% 60%",lazy=False)}<div class="glass"><h1>The interior design blog</h1><p>Guides to fine materials, beautiful rooms and light, with a checklist in every story.</p><a class="btn" href="#subscribe">{"Follow the journal" if LIVE and not MAIL else "Get new stories by email"}</a></div></div></section><section class="wrap posts">{posts}</section>''')
    rss=''.join(f'<item><title>{e(a["title"])}</title><link>{URL}{a["url"]}</link><guid>{URL}{a["url"]}</guid><pubDate>{email.utils.format_datetime(datetime.datetime.fromisoformat(a["date"]+"T09:00:00+03:00"))}</pubDate><category>{e(SEC[a["section"]][0])}</category><description>{e(f"""<p><a href="{URL}{a["url"]}"><img src="{URL}img/{a["cover"]}.jpg" alt="{e(a["alt"])}" width="600"></a></p><p>{e(a["excerpt"])}</p><p><a href="{URL}{a["url"]}">Read the story</a></p>""")}</description><enclosure url="{URL}img/{a["cover"]}.jpg" type="image/jpeg" length="{os.path.getsize("static/img/"+a["cover"]+".jpg")}"/></item>' for a in A)
    open(OUT+'/feed.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>The Travertine Journal</title><link>{URL}</link><atom:link href="{URL}feed.xml" rel="self" type="application/rss+xml"/><description>Interior design, fine materials and beautiful homes.</description><language>en</language>{rss}</channel></rss>')
    simple=lambda f,t,d,b:page(f,t,d,f'<section class="wrap intro narrow"><h1>{t}</h1></section><div class="text plain">{b}</div>')
    simple('about.html','About the Journal','The Travertine Journal is an online magazine about interior design, fine materials and beautiful homes.','<p>The Travertine Journal is an online magazine about interior design, fine materials and beautiful homes.</p><p>We look closely at the things that make a room feel calm and generous: the vein in a piece of marble, the fold of a linen curtain, the warmth of a lamp at the end of the day. Each story explains why a room works and how you can use the same idea at home.</p><p>The name comes from travertine, the cream-coloured stone that shaped ancient Rome and still brings warmth to modern interiors.</p><h2>Stories and videos</h2><p>New stories appear here, and slow, narrated room tours appear on our <a href="'+YT+'">YouTube channel</a>.</p><h2>Advertising and partnerships</h2><p>When a brand pays for a story or a link, we label it clearly, so you always know what you are reading.</p>')
    simple('contact.html','Contact','Contact The Travertine Journal about stories, images and partnerships.','<p>We would love to hear from you about stories, photography, corrections and partnerships.</p>'+(f'<p><strong>Email:</strong> <a href="mailto:{EMAIL}">{EMAIL}</a></p>' if EMAIL else f'<p>You can reach us through our <a href="{YT}">YouTube channel</a>.</p>' if LIVE else '<p><strong>Email:</strong> [EMAIL ADDRESS]</p>'))
    X=('<p>The Travertine Journal is a reading website. You can read every page without an account.</p><h2>Information we receive</h2><p>If you email us, we receive your address and your message, and we use them only to reply.</p><p>Our hosting provider, GitHub Pages, may record technical details such as your IP address to keep the service secure.</p><h2>Email updates</h2><p>If you subscribe, we keep your email address so that we can send you new stories. Our email provider, Mailrelay, stores the address and sends the messages for us, and it may record whether a message was opened. Every email includes a link to unsubscribe, and you can also ask us to delete your address.</p><h2>Cookies</h2><p>The site itself sets no cookies and uses no advertising. We will update this page before that changes.</p><h2>Pinterest images</h2><p>Some stories show photos embedded from Pinterest, with a credit and a link to the original pin. On those pages your browser loads the photos and a small script from Pinterest, which receives technical details such as your IP address and may set cookies under its own privacy policy.</p><h2>Videos</h2><p>Our video player connects to YouTube only after you press play. YouTube then receives technical details such as your IP address and may store information in your browser, under its own privacy policy.</p><h2>Share buttons</h2><p>The share buttons are simple links. Pinterest, Facebook, WhatsApp and X receive information only when you choose one.</p><h2>Links to other sites</h2><p>Some links lead to YouTube and other websites, which have their own privacy policies.</p><h2>Your choices</h2><p>You can ask us to delete an email conversation at any time through our <a href="contact.html">contact page</a>.</p>')
    simple('privacy.html','Privacy Policy','How The Travertine Journal handles visitor information.',re.sub('<h2>Email updates</h2>.*?(?=<h2>)','',X) if LIVE and not MAIL else X)
    use=sorted({v for k,v in SRC.items()}|{39})
    simple('photo-credits.html','Photo Credits','The photographers whose work appears in The Travertine Journal.','<p>Beautiful photographs make these stories possible. Thank you to the photographers who share their work on Unsplash and Pexels.</p><ul>'+''.join(f'<li>{n}: '+', '.join(f'<a href="{CR[i]["link"]}">photo {j}</a>' for j,i in enumerate(ids,1))+'</li>' for n,ids in sorted({CR[u]["photographer"]:[i for i in use if CR[i]["photographer"]==CR[u]["photographer"]] for u in use}.items()))+'</ul>')
    page('404.html','Page not found','This page has moved.','<section class="wrap intro"><h1>We could not find that page</h1><p>It may have moved. <a href="index.html">Return to the journal</a></p></section>')
    urls=['','blog.html']+[k+'.html' for k in SEC]+[a['url'] for a in A]+['about.html','contact.html','privacy.html','photo-credits.html']
    open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{URL}{u}</loc></url>' for u in urls)+'</urlset>')
    open(OUT+'/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {URL}sitemap.xml\n')
    if LIVE:open(OUT+'/CNAME','w').write('travertinejournal.com\n');open(OUT+'/.nojekyll','w').write('')
main()
if LIVE:
    for f in ('sitemap.xml','feed.xml'):
        t=open(f'{OUT}/{f}').read();open(f'{OUT}/{f}','w').write(clean(t))
# check every local link, image and anchor
bad=0
for f in glob.glob(OUT+'/*.html'):
    s=open(f).read()
    for u in re.findall(r'(?:href|src)="([^"]+)"',s):
        if u.startswith(('http','mailto')):continue
        p,_,h=u.partition('#');t=f'{OUT}/{p}' if p else f
        t=t if os.path.exists(t) else t+'.html'
        if not os.path.exists(t):print('MISSING',f,u);bad=1
        elif h and f'id="{h}"' not in open(t).read():print('NO ANCHOR',f,u);bad=1
print('pages',len(glob.glob(OUT+'/*.html')),'links ok' if not bad else 'PROBLEMS')
