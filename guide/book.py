"""Generate the fixed-layout reading edition from approved sources."""
from pathlib import Path
import csv
import json

pages = []
css = ''.join('@font-face{font-family:'+k+';src:url(fonts/'+n+'.ttf);font-weight:100 900}'
              for k,n in zip('gmd',['geist','manrope','geistmono'])) + """
@page{size:1440px 900px;margin:0}
*{box-sizing:border-box;print-color-adjust:exact;-webkit-print-color-adjust:exact}
body{margin:0;background:#ddd;color:#141414;font:420 24px/1.42 g}
main{width:1440px;height:900px;position:relative;background:#fafafa;break-after:page;padding:58px 96px}
header,footer,section,nav{display:flex;align-items:center;justify-content:space-between;gap:24px}
header,footer,small{font:450 17px/24px d}
footer{position:absolute;bottom:46px;left:96px;right:96px}
h1{font:720 68px/1.08 m;letter-spacing:-.04em;margin:50px 0 40px}
h2{font:600 32px/40px g;letter-spacing:-.03em;margin:0 0 12px}
p{margin:16px 0 0}article{flex:1}figure{display:grid;place-items:center;margin:0;background:#eee;flex:1;height:306px}
.dark{background:#111;color:#fafafa}.deep{background:#053f42;color:white}
em{color:#006f60;font-style:normal}.deep em,.dark em{color:#65e1c5}
aside{margin-top:26px;max-width:1190px;font:420 22px/1.38 g}
nav{border-top:1px solid #8886;padding:8px 0}b{font-weight:600}
@media screen{main{margin:20px auto}}
"""
def img(f,w):
    return f'<img src="../assets/{f}.svg" width="{w}">'
def panel(f,w,c=''):
    return f'<figure class="{c}">{img(f,w)}</figure>'
def page(label,title,s,foot='',theme=''):
    i=len(pages)+1
    pages.append(f'<main class="{theme}"><header>OMERA　 /　 {label.upper()}<span>IDENTITY　　 1.0</span></header><h1>{title}</h1>{s}<footer>{foot}<span>{i:02}　 /　 BERRYUIKI</span></footer></main>')
def row(*items):
    return '<section>'+''.join(items)+'</section>'
def cols(*pairs):
    return row(*(f'<article><h2>{a}</h2>{b}</article>' for a,b in pairs))
def note(t):
    return '<aside>'+t+'</aside>'

page('BerryUIKI','',f'<div style="margin-top:155px">{img("w6/reverse",520)}</div><h1>Brand identity<br><em>Guidelines 1.0</em></h1><div style="position:absolute;right:96px;top:420px">{img("f1/night",278)}</div>','CREATIVE CONTINUITY','deep')
page('Strategy','Build on what you create.',
     '<div style="width:1060px;font:550 44px/1.22 g;letter-spacing:-.025em">Omera helps creators find a previous result, understand how it was made and decide what to carry forward.</div><br><br>'+
     cols(('Precision','Keep similar versions easy to tell apart.'),('Ownership','Explain what happens to each original.'),('Discovery','Give artwork neutral surroundings.'),('Continuity','Keep work close to its context.'))+
     note('Design for creators comparing iterations and designers collecting references. Keep the voice direct. “Copy prompt” tells the reader exactly what will be reused.'),'LOCAL-FIRST CREATIVE ASSET MANAGER AND PROMPT STUDIO')
page('Architecture','One product, three contexts.',
     row(panel('w6/ink',300),panel('credits/reverse',380,'dark'),panel('applications/joint',386))+'<br>'+
     cols(('Product','Use Omera in navigation, listings and launcher names.'),('Creator','Use Omera by BerryUIKI for credits, About and splash.'),('Family','Reserve Cuevell / Omera for joint communications.'))+
     note('Cuevell is the strategic parent. Avoid claims of automatic transfers or shared storage.'),'NAMING　 /　 W6 IS OUTLINED ARTWORK')
page('Symbol','Facet <em>/ F1</em>',
     row(panel('f1/jade',211),panel('f1/night',211,'dark'),panel('f1/ink',150),panel('f1/reverse',150,'dark'))+
     note('Use Jade on light surfaces and Night on charcoal. For one ink, choose Ink or Reverse. Preserve the open seams and both facets. Keep the entire silhouette visible.'),'LIGHT　　　 NIGHT　　　 INK　　　 REVERSE')
page('Clear space','Keep the initial clear.',
     row('<figure><div style="padding:42px;border:2px dashed #008c78">'+img('f1/jade',210)+'</div></figure>',
         '<figure><div style="padding:38px;border:2px dashed #008c78">'+img('w6/ink',360)+'</div></figure>')+
     note('Leave at least 20% of the F1 width around the symbol and 40% of the lettering height around W6 or the credit. Use separate regions. An adjacent symbol doubles the initial O. Never substitute F1 for a letter, distort paths or add effects.')+
     note('Minimum digital widths at 1×　 ·　 F1 24 px　 /　 W6 88 px　 /　 Credit 240 px. Use the dedicated app icon for smaller launchers.'),'DASHED GUIDES INDICATE EXCLUSION AREAS')
palette=json.loads(Path('tokens/colors.json').read_text())
band=''.join(f'<div style="flex:1;background:{v};color:{"white" if int(k)>=700 else "#111"};height:290px;padding:14px 10px"><h2>{k}</h2><br><br><br><br><small>{v}</small></div>' for k,v in palette['jade'].items())
page('Color','Jade <em>/ 600 + 900</em>','<div style="display:flex">'+band+'</div>'+
     note('The original symbol pairs #008C78 with #053F42. For campaigns, Jade 300 on 900 gives 7.31 to 1. White on Jade 600 gives 4.18 to 1. Reserve that combination for large lettering or decoration.')+note('Use 700 for everyday links on white and 400 on charcoal. Underline links and pair status colors with a symbol and text.'),'OPAQUE sRGB　 /　 11 STEPS')
def theme(t):
    v=palette[t]
    return f'<article style="padding:32px;background:{v["surface"]};color:{v["text"]}"><h2>{t.title()}</h2>'+''.join(f'<nav><span>{k.title()}</span><small>{v[k]}</small><div style="width:124px;height:24px;background:{v[k]}"></div></nav>' for k in ['canvas','text','secondary','primary','accent','focus','selected'])+'</article>'
page('Roles','Color follows the task.',row(theme('light'),theme('dark'))+
     note('Reserve Jade for one priority action. Separate focus rings from controls. Pair selection with a check and an edge.'),'158 TESTED PAIRS　 /　 TEXT 4.5 TO 1　 /　 ESSENTIAL GRAPHICS 3 TO 1')
page('Typography','Balance <em>/ Aa 01</em>',
     '<div style="font:720 104px/108px m;letter-spacing:-.04em">Tidal Forms</div><p style="font:600 32px/40px g">Light and material</p><p>Light passes through cast glass, water and folded paper.</p><p style="font:450 22px d;color:#65E1C5">O1_Il0.tif　　 4096 × 3072　　 48.02 MB</p><br><br>'+
     cols(('Manrope 720','Campaigns and display. Break lines at phrase boundaries.'),('Geist 420–600','Headings, descriptions, filenames and editable prompts.'),('Geist Mono 450','Dimensions, IDs and values. Right-align numeric columns.')),'USE ORIGINAL W6 VECTORS FOR THE NAME','dark')
rows=list(csv.DictReader(Path('tokens/type.csv').open()))
def scale(rs):
    return '<article>'+''.join(f'<nav><b>{r["role"]}</b><small>{r["weight"]}　 {r["size_px"]}/{r["line_px"]}　 {r["tracking_em"]} em</small></nav>' for r in rs)+'</article>'
page('Typography','Reading rhythm.',row(scale(rows[:7]),scale(rows[7:]))+
     note('Use a local CJK sans with natural tracking. Start with PingFang SC or Microsoft YaHei. Set Chinese body at 18/30, 16/27 or 14/24. Check punctuation, extensions, 0/O and 1/l/I at actual size on each platform.'),'ROLE　　 WEIGHT　　 SIZE / LEADING IN PX　　 TRACKING')
grid='<div style="display:grid;grid-template-columns:repeat(12,1fr);gap:24px">'+12*'<div style="background:#D7F7EE;height:230px"></div>'+'</div>'
page('Layout','A shared baseline.',grid+'<br>'+
     cols(('1440　/　12 columns','96 px margins and 24 px gutters. Keep copy separate from artwork.'),('1080　/　6 columns','72 px margins and 24 px gutters. Protect the central 80%.'),('360　/　4 columns','24 px margins and 12 px gutters. Stack media below copy.'))+
     note('Use an 8 px spacing unit with a 4 px half step. Align to column edges. Give each surface one focal point.'),'55% SWISS STRUCTURE　　 25% CREATIVE COLLECTION　　 20% GEOMETRIC CONTINUITY')
page('Graphics','One treatment per surface.',
     row(panel('graphics/macro-dark',400,'deep'),panel('graphics/triptych-light',330),panel('graphics/contour-dark',400,'dark'))+'<br>'+
     cols(('A　 Macro Crop','Lead campaigns with the cut and gap visible. Only the supporting artwork may bleed.'),('B6　 Triptych','Frame curated work in three windows. Keep the image itself intact in everyday previews.'),('C　 Contour','Reserve for occasional features. Allow 200 px or more and check fine lines at output size.')),'KEEP ORNAMENT AWAY FROM WORKING COLLECTIONS')
page('Editorial','Three windows, one collection.',
     '<div style="text-align:center">'+img('graphics/triptych-light',1050)+'</div>'+
     note('Repeat three 42-unit windows with a 6-unit gap. The visible height is 41 units. Keep the softened diagonal at the upper left and lower right. Choose images with clear corners. If cropping changes the meaning, keep rectangular frames.')+
     note('Avoid tiny standalone rows. They can read as pagination or progress.'),'H　 /　 EVERYDAY EDITORIAL')
page('Platforms','Recognizable at launch.',
     row(panel('icons/windows',234,'dark'),panel('icons/small',160),panel('icons/macos',270,'deep'),panel('icons/avatar',226,'dark'))+'<br>'+
     cols(('Windows','Use Omera.ico. At 16–24 px the reverse mark sits on deep Jade.'),('macOS','Use Omera.icns. Preserve the transparent perimeter and integral tile.'),('Avatar','Center the full symbol inside the safe area. Check circular crops.')),'VERIFY AT NATIVE SCALE ON LIGHT AND DARK DESKTOPS')
page('Applications','A quiet opening.',row(img('applications/splash-light',612),img('applications/splash-dark',612))+
     note('Use the matching 1440 × 900 splash artwork. Keep F1 centered in its own region and anchor the creator credit below. Preserve the full canvas. Recompose for narrow displays to keep the credit legible.'),'SPLASH　 /　 LIGHT AND DARK','deep')
page('Applications','From banner to square.',row(img('applications/github',768),img('applications/social',424))+
     note('Use the wide artwork for repository previews and the square edition for social posts. Preserve the headline and W6. Use the dedicated avatar for profile images.'),'GITHUB　 /　 1280 × 640　　　 SOCIAL　 /　 1080 × 1080')
page('Delivery','Choose the right master.',
     cols(('Vector','Use SVG for scalable artwork. Keep fills, geometry, proportions and viewBox intact.'),('Raster','Choose a PNG at or above the target resolution. Never enlarge a small export.'),('Desktop','Use ICO or ICNS directly. Test installation, launch and theme changes before rollout.'))+
     '<br><br>'+row(img('applications/campaign',548),'<article><h2>Before handoff</h2>Verify SHA-256 values in the manifest. Review contrast in context. Keep font notices with distributed fonts. Product deployment has its own review.</article>'),'OMERA BY BERRYUIKI　　 /　　 1.0')
Path('guide/index.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><title>Omera • Brand Identity 1.0</title><style>'+css+'</style>'+''.join(pages)+'</html>')
