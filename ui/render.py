from pathlib import Path
import json
icons=dict(all='M3 5H21V19H3ZM3 16L9 10L14 15L17 12L21 16M16 8h.1',star='M12 3L15 9L22 10L17 15L18 21L12 18L6 21L7 15L2 10L9 9Z',inbox='M2 14L6 5H18L22 14V19H2ZM2 14H8L10 16H14L16 14H22',folder='M3 6Q3 4 5 4H10L12 7H19Q21 7 21 9V18Q21 20 19 20H5Q3 20 3 18Z',album='M3 7H17V21H3ZM7 3H21V17M3 18L9 12L13 16L17 13',grid='M3 3H10V10H3ZM14 3H21V10H14ZM3 14H10V21H3ZM14 14H21V21H14Z',water='M3 3H10V14H3ZM14 3H21V9H14ZM3 18H10V21H3ZM14 13H21V21H14Z',table='M3 4H21V20H3ZM3 9H21M3 14H21M10 9V20',plus='M5 12H19M12 5V19',down='M6 9L12 15L18 9',back='M15 5L8 12L15 19',next='M9 5L16 12L9 19',close='M5 5L19 19M19 5L5 19',search='M16 16L21 21M18 10.5A7.5 7.5 0 1 1 3 10.5A7.5 7.5 0 1 1 18 10.5',panel='M3 4H21V20H3ZM15 4V20',left='M3 4H21V20H3ZM9 4V20',filter='M3 6H21M6 12H18M10 18H14',sort='M5 4V20L2 17M5 20L8 17M11 5H21M11 11H18M11 17H15',more='M4 12H4.1M12 12H12.1M20 12H20.1',check='M4 12L9 17L20 6',copy='M8 8H20V21H8ZM4 16V3H16',stack='M2 8L12 3L22 8L12 13ZM2 12L12 17L22 12M2 16L12 21L22 16',lock='M5 10H19V21H5ZM8 10V7A4 4 0 0 1 16 7V10M12 14V17',shield='M12 2L21 6V11Q20 18 12 22Q4 18 3 11V6ZM8 11L11 14L16 9',db='M3 6C3 1 21 1 21 6S3 11 3 6V18C3 23 21 23 21 18V6M3 12C3 17 21 17 21 12',chart='M4 4V20H21M9 15V11M14 15V5M19 15V8',tag='M3 3H12L21 12L12 21L3 12ZM8 8H8.2',activity='M2 12H7L10 4L14 20L17 12H22',box='M12 2L21 7V17L12 22L3 17V7ZM3 7L12 12L21 7M12 12V22',compare='M3 8H21L16 3M21 16H3L8 21',up='M12 16V3M7 8L12 3L17 8M3 14V21H21V14',edit='M4 15L17 2L22 7L9 20L3 21Z',warning='M12 3L22 21H2ZM12 10V14M12 17H12.1')
def I(k,fill=False):
 return f'<svg viewBox="0 0 24 24" style="{"fill:currentColor" if fill else ""}"><path d="{icons[k]}"/></svg>'
def btn(t,k='',c=''):return f'<div class="btn {c}">{I(k) if k else ""}{t}</div>'
def div(c,s):return f'<div class="{c}">{s}</div>'
def row(s):return div('row',s)
def between(s):return div('between',s)
grow='<div class="grow"></div>'
sep='<div class="sep"></div>'
def logo():return f'<img src="w6/{"reverse" if dark else "ink"}.svg">'
def header(compact=False):
 return '<header><div class="lights">'+''.join(f'<b style="background:#{c}"></b>' for c in ['ff6159','ffbd44','29c941'])+'</div>'+logo()+sep+I('left')+('' if compact else row('设计素材库'+I('down')))+grow+div('row search',I('search')+'搜索文件、提示词、模型'+grow+'<kbd>/</kbd>')+grow+row(I('shield')+'遮罩已开')+btn('导入','up','primary')+I('panel')+'</header>'
def nav(k,t,n='',on=False):
 return div('nav'+(' active' if on else ''),I(k)+t+grow+f'<small>{n}</small>')
def group(t):return div('group between',t+I('plus'))
def side():
 return '<aside>'+nav('all','全部图像','2,486',True)+nav('star','收藏夹','186')+nav('inbox','收件箱','24')+group('文件夹')+nav('folder','Studio','836')+nav('folder','References','632')+nav('folder','ComfyUI','1,018')+group('智能文件夹')+nav('filter','高评分','326')+nav('filter','未添加标签','75')+group('相册')+nav('album','材质研究','48')+nav('album','建筑与空间','114')+nav('album','自然光影','73')+group('标签')+row('<div style="margin-left:10px"></div>'+''.join(div('pill',x) for x in ['玻璃','摄影','参考']))+grow+'<hr>'+nav('chart','提示词统计')+nav('box','模型管理')+nav('db','数据库')+'</aside>'
def footer(n=1):
 return '<footer>'+row('<i style="background:var(--omera-success)" class="point"></i>已索引 2,486 项'+sep+f'已选 {n} 项')+row('本地素材库'+sep+I('activity')+'任务中心')+'</footer>'
names=['Arc_07.jpg','Jade knot_04.png','Fold_03.tif','Mist_12.jpg','Breaker.jpg','Calla_01.png','Cobalt chair.png','Dune_05.jpg','Alloy_02.png','Canopy.jpg','Volume_08.jpg','Apricot_01.png','Bloom.jpg','Portrait.jpg','Linen.jpg','Shore.jpg']
def photo(i,w,h=None,c='',s=''):
 h=h or w
 z=max(w,h)*1.028
 return f'<div class="photo {c}" style="width:{w}px;height:{h}px;background-size:{4*z}px;background-position:{(w-z)/2-i%4*z}px {(h-z)/2-i//4*z}px">{s}</div>'
def stars(n):return div('row stars',''.join(I('star',j<n) for j in range(10)))
def kv(a,b):return div('between kv',f'<small>{a}</small><code>{b}</code>')
prompt='A continuous knot of ribbed jade glass on a limestone plinth, warm side light, soft caustics, studio photograph.'
def inspector():
 return '<div class="ins">'+between('<h3>参数详情</h3>'+I('close'))+photo(1,284,218)+'<h2>Jade knot_04.png</h2>'+between('<small>2048 × 2048　 ·　 6.42 MB</small>'+I('star',True))+div('row links','<span class="here">概览</span><span>生成参数</span><span>文件</span>')+between(stars(8)+I('more'))+'<br>'+row(div('pill','玻璃')+div('pill','静物')+div('pill','材质研究')+I('plus'))+'<hr>'+between('<h3>提示词</h3>'+I('copy'))+f'<p style="margin-top:10px">{prompt}</p><hr>'+''.join(kv(k,v) for k,v in [('来源','ComfyUI'),('模型','SDXL Base 1.0'),('采样器','DPM++ 2M'),('步数 / CFG','30 / 6.5'),('种子','418920731')])+'<hr>'+row(btn('复制提示词','copy','primary')+btn('查找相似','search'))+'</div>'
def tools(view,compact=False):
 return div('bar','<h1>全部图像</h1><small>2,486</small>'+grow+btn('筛选','filter')+row(I('sort')+('' if compact else '修改时间'+I('down')))+sep+('' if compact or view=='table' else '<div class="slider"></div>')+div('tabs',''.join(div('tool'+(' on' if k==view else ''),I(k)) for k in ['grid','water','table'])))
def card(i,h,w=236,selected=(1,)):
 extra=div('badge row',I('stack')+' 6') if i==1 else div('badge row',I('stack')+' 3') if i==6 else ''
 if i in selected:extra+=div('tick',I('check'))
 return '<div>'+photo(i,w,h,'chosen' if i in selected else '',extra)+div('caption between',div('cut',names[i])+(I('star',True) if i in (1,5,9) else '<small>'+names[i].split('.')[-1].upper()+'</small>'))+'</div>'
def save(n,s,dark=False):
 Path(n+'.html').write_text(f'<!doctype html><html lang="zh-CN" data-omera-theme="{"dark" if dark else "light"}"><meta charset="utf-8"><title>Omera · {n}</title><link rel="stylesheet" href="ui.css"><main>{s}</main></html>')
def gallery(view):
 if view=='grid':return div('grid',''.join(card(i,236) for i in range(16)))
 if view=='water':return '<div class="grid">'+''.join('<div style="display:grid;align-content:start;gap:20px">'+''.join(card(i,[285,236,175,290,180,280,240,170,250,190,280,224,241,265,194,220][i]) for i in range(j,16,4))+'</div>' for j in range(4))+'</div>'
 return div('table',div('tr',''.join(div('',t) for t in ['文件名','尺寸','格式','大小','修改时间 ↓']))+''.join(div('tr'+(' active' if i==1 else ''),row(photo(i,46)+names[i])+''.join('<code>'+v+'</code>' for v in ['2048 × 2048' if i%2 else '1536 × 1536',names[i].split('.')[-1].upper(),f'{[3.26,6.42,9.18,2.54][i%4]} MB',f'12-31　{18-i:02}:24'])) for i in range(14)))
for n,dark,view in [('01',False,'grid'),('02',True,'grid'),('03',True,'water'),('04',False,'table')]:
 save(n,header()+div('shell',side()+div('center',tools(view)+gallery(view))+inspector())+footer(),dark)
def top(t):return '<header>'+I('back')+'返回素材库'+sep+'<h2>'+t+'</h2>'+grow+I('more')+I('close')+'</header>'
save('05',top(names[1])+div('shell','<div class="grow" style="display:grid;place-items:center">'+photo(1,748)+row(I('back')+'2 / 16'+I('next')+sep+'适合窗口')+'</div>'+inspector())+footer(),True)
def diff(i,t):
 return '<article style="padding:32px;background:var(--paper);width:746px;border-radius:10px">'+between('<h2>'+names[i]+'</h2>'+btn('复制提示词','copy'))+'<br>'+photo(i,682,324)+'<br><h3>正向提示词</h3><p style="font-size:18px;line-height:32px;margin:16px 0 36px">A continuous knot of <span class="active">'+t+'</span>, studio photograph.</p><hr>'+kv('模型','SDXL Base 1.0')+kv('采样器','DPM++ 2M')+kv('步数 / CFG','30 / 6.5')+div('active',kv('种子',str(418920730+i)))+'<hr>'+row(I('check')+'负向提示词相同')+'</article>'
save('06',top('提示词对比')+'<div style="padding:30px 48px">'+between('<h1>比较生成参数</h1>'+row('2 项差异'+btn('仅看差异','filter')))+'<br>'+row(diff(1,'ribbed jade glass on a limestone plinth, warm side light, soft caustics')+diff(8,'polished chrome on a grey backdrop, soft overhead light'))+'</div>',True)
dark=False
save('07',header(True)+div('shell','<aside style="width:80px;align-items:center;gap:27px;padding-top:30px">'+''.join(I(k) for k in ['all','star','inbox','folder','album','tag','db'])+'</aside>'+div('center',tools('grid',True)+'<div style="display:grid;grid-template-columns:repeat(3,236px);gap:18px 16px;justify-content:center;padding:4px">'+''.join(card(i,236) for i in range(6))+'</div>'))+footer())
def sample(t,s):return '<div style="margin:30px 0"><small>'+t+'</small><div style="margin-top:12px">'+s+'</div></div>'
def pane(t):
 return f'<article data-omera-theme="{t}" style="background:var(--paper);color:var(--ink);flex:1;padding:36px;height:856px"><h1>{t.title()}</h1>'+sample('操作　 /　 34 px',row(btn('导入','up','primary')+btn('应用筛选','check','accent')+btn('取消')+btn('更多','more')))+sample('键盘焦点　 /　 2 px + 3 px','<div style="outline:2px solid var(--omera-focus);outline-offset:3px;border-radius:7px">'+btn('搜索素材','search')+'</div>')+sample('当前范围',nav('all','全部图像','2,486',True))+sample('选中与堆叠',row(card(1,114,152)+card(2,114,152)+card(6,114,152)))+sample('反馈与恢复',''.join('<div class="row" style="height:36px;color:var(--omera-'+c+')">'+I(k)+s+'</div>' for c,k,s in [('success','check','已添加到相册'),('info','activity','正在建立索引　428 / 836'),('warning','lock','只读文件夹，无法移动原文件'),('error','warning','找不到原文件，请检查文件夹位置')]))+'</article>'
save('08','<div style="padding:44px 60px;background:#e8e8e8;height:100%">'+between('<h1>Omera　 /　 组件与状态</h1><code>UI SYSTEM　　 01</code>')+'<br>'+row(pane('light')+pane('dark'))+'</div>')
def classic(n,src):
 Path(n+'.html').write_text(Path(src+'.html').read_text().replace('<html ','<html data-style="classic" '))
classic('09','02')
classic('10','01')
def line(a,b,c=''):
 return div('chunk between','<div><h3>'+a+'</h3><small>'+b+'</small></div>'+c)
def actions(t):return div('row action',btn('取消')+btn(t,'','primary'))
def modal(n,t,s,base='01',width=640):
 html=Path(base+'.html').read_text()
 inner=between('<h2>'+t+'</h2>'+I('close'))+'<hr>'+s
 Path(n+'.html').write_text(html.replace('</main>',div('veil',f'<div class="modal" style="width:{width}px">'+inner+'</div>')+'</main>'))
def opts(t):return btn(t+'　⌄')
modal('11','导入素材','<p>选择素材的存放方式。原文件会保留在当前位置。</p>'+div('box active',between(row(I('folder')+'关联本地文件夹')+I('check'))+'<br>仅建立索引，文件仍由原文件夹管理。')+line('复制到素材库','创建独立副本，需要额外磁盘空间。',I('next'))+line('来源','Pictures / Studio / Glass',btn('更改'))+line('只读模式','防止在 Omera 中移动、重命名或删除源文件。',btn('已开启','lock'))+actions('开始索引'))
def settings():
 return '<div class="row" style="align-items:stretch;gap:32px"><div style="width:200px">'+''.join(nav(k,t,'',i==1) for i,(k,t) in enumerate([('all','通用'),('grid','显示'),('stack','堆叠'),('db','团队与数据库'),('lock','备份'),('compare','快捷键')]))+'</div>'+div('grow','<h2>显示</h2>'+line('外观','跟随系统或固定明暗模式。',opts('跟随系统'))+line('强调色','青蓝表示操作，琥珀黄表示评分与收藏。',opts('经典蓝黄'))+row(''.join(f'<div style="margin:18px 0;padding:18px;background:{bg};border:1px solid var(--line);border-radius:9px;width:49%;color:{c}"><b>{t}</b><br><br>'+row('<span style="color:'+a+'">'+I('check')+'</span><span style="color:'+b+'">★ ★ ★ ★</span>')+'</div>' for bg,c,t,a,b in [('#fff','#111','浅色','#0C6F7C','#8A5F00'),('#18181D','#fff','深色','#12B5CB','#D9990F')]))+line('缩略图','保留固定宽度，按窗口宽度重新排列。',opts('236 px'))+line('文件名','显示在网格缩略图下方。',btn('开启','check'))+line('隐私遮罩','隐藏敏感内容预览。',btn('开启','shield'))+actions('保存设置'))+'</div>'
modal('12','设置',settings(),'09',950)
modal('13','筛选图像',line('评分','至少 8 分',stars(8))+line('文件类型','可选择多个格式',row(div('pill active','✓ PNG')+div('pill','JPG')+div('pill','WebP')))+line('模型','按生成模型筛选',opts('SDXL Base 1.0'))+line('来源','按生成工具筛选',opts('ComfyUI'))+line('时间范围','按修改日期',opts('最近 30 天'))+between('<br><br>')+between('重置筛选'+btn('查看 36 项','','accent')),'02')
def drawer(n,t,s):
 Path(n+'.html').write_text(Path('01.html').read_text().replace('</main>',div('veil',div('drawer',between('<h2>'+t+'</h2>'+I('close'))+'<hr>'+s))+'</main>'))
drawer('14','任务中心','<small>正在进行　1</small>'+div('box',between('建立索引<code>51%</code>')+'<div style="background:var(--line);height:5px;margin:16px 0"><div style="height:100%;width:51%;background:var(--jade)"></div></div><small>Studio　 ·　 428 / 836 项</small>')+'<br><small>需要处理　1</small>'+line('无法读取 2 个文件','检查源文件位置和读取权限。',I('warning'))+'<br><br><small>已完成</small>'+line('导出 18 项','今天　14:32',I('check'))+line('生成缩略图','今天　14:16',I('check')))
modal('15','键盘快捷键',''.join(line(t,b,'<kbd>'+k+'</kbd>') for t,b,k in [('快速查看','当前选中图像','Space / Enter'),('选择全部','仅当前已加载项','⌘ A'),('搜索','聚焦搜索框','/'),('收藏','切换收藏状态','F'),('评分','0 清除评分，Shift + 0 设为 10 分','1 – 9'),('遮罩','切换敏感内容遮罩','Shift M'),('导航 / 详情','展开或收起面板','B / I'),('返回','优先关闭顶层弹窗','Esc')]),'02')
Path('16.html').write_text(Path('10.html').read_text().replace('<main>','<main class="win">').replace('<kbd>/','<kbd>Ctrl F'))
dark=False
def empty(n,t,p,k,b):
 save(n,header()+div('shell',side()+'<div class="grow" style="display:grid;place-items:center"><div style="text-align:center">'+I(k)+'<br><br><h1>'+t+'</h1><br><p class="mut">'+p+'</p><br>'+row(grow+btn(b,'','primary')+grow)+'</div></div>')+footer(0))
empty('17','没有符合条件的素材','尝试清除当前筛选，或减少搜索关键词。','search','清除筛选')
save('18','<div style="margin:auto;width:820px">'+logo()+'<h1 style="margin:50px 0 24px;font-size:34px">建立你的第一个素材库</h1>'+between(''.join(photo(i,262,186) for i in [0,1,2]))+'<br>'+line('关联已有文件夹','在本地建立索引，原文件保留在当前位置。',btn('选择文件夹','folder','primary'))+line('导入文件','复制所选文件到素材库。',btn('选择文件','up'))+line('打开已有素材库','选择已有的本地数据库。',btn('选择数据库','db'))+'</div>')
s=div('bar','<h2>已选 3 项</h2><small>已加载 120 / 2,486</small>'+grow+btn('添加标签','tag')+btn('加入相册','album')+btn('导出','up','primary')+I('close'))
save('19',header()+div('shell',side()+div('center',s+div('grid',''.join(card(i,236,selected=(0,1,2)) for i in range(16))))+'<div class="ins">'+between('<h3>批量操作</h3>'+I('close'))+line('选择范围','仅对已选的 3 个文件生效。')+line('评分','设置相同评分',I('star'))+line('标签','保留已有标签',I('tag'))+line('相册','添加到指定相册',I('album'))+line('导出副本','保留原文件',I('up'))+'</div>')+footer(3))
modal('20','导出 3 个文件',line('目标文件夹','Pictures / Exports',btn('更改'))+line('文件格式','保留原始格式和尺寸',opts('原始文件'))+line('同名文件','已有文件保持不变',opts('跳过'))+div('box','导出副本不会移动或删除原文件。')+actions('导出副本'),'19')
modal('21','无法移动所选文件',div('box',row(I('lock')+'Studio / Glass　 ·　 只读文件夹'))+'<p>3 个文件均未移动。你可以导出副本，或在文件夹设置中检查只读状态。</p>'+div('row action',btn('关闭')+btn('导出副本','up','primary')),'19')
modal('22','移动到废纸篓？',row(photo(1,76)+'Jade knot_04.png')+'<br><p>原文件将从 Studio 文件夹移到系统废纸篓。此操作会影响引用该文件的相册。</p>'+div('row action',btn('取消')+'<div class="btn" style="color:var(--omera-error)">移到废纸篓</div>'))
modal('23','模型管理',div('row search',I('search')+'搜索模型名称或哈希')+''.join(line(t,b,btn('详情')) for t,b in [('SDXL Base 1.0','Checkpoint　 ·　 326 项'),('Studio Glass','LoRA　 ·　 48 项'),('Natural Light','LoRA　 ·　 27 项')]),'09',780)
modal('24','ComfyUI　 /　 任务队列',div('box',between(row(I('activity')+'已连接　 ·　 localhost')+btn('断开连接')))+line('执行中　 /　 Jade knot','KSampler　 ·　 18 / 30 步','60%')+'<div style="height:5px;background:var(--line)"><div style="background:var(--jade);width:60%;height:100%"></div></div><br>'+line('等待中　 /　 Alloy','队列位置 1',I('stack'))+line('最近完成　 /　 Cobalt chair','已完成',I('check')),'02',760)
Path('05.html').write_text(Path('05.html').read_text().replace(photo(1,284,218),''))
