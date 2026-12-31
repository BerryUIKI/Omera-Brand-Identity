// Run in the repository root with @resvg/resvg-js 2.6.2.
const { Resvg } = require('@resvg/resvg-js')
const fs = require('node:fs')
const path = require('node:path')
const out = process.argv[2]
if (!out) throw Error('Supply an output directory')
function png(source, dest, width) {
  const options = {font:{loadSystemFonts:false},fitTo: {mode:'width', value:width}}
  const image = new Resvg(fs.readFileSync('assets/'+source+'.svg'), options).render()
  const file = path.join(out,'png',dest+'.png')
  fs.mkdirSync(path.dirname(file), {recursive:true})
  fs.writeFileSync(file,image.asPng())
}
for (const platform of ['windows','macos']) {
  for (const n of [16,20,24,32,40,48,64,128,256,512,1024]) {
    png('icons/'+(platform==='windows' && n<=24?'small':platform),platform+'/'+n,n)
  }
}
for (const folder of ['f1','w6','credits','graphics','icons','applications']) {
  for (const f of fs.readdirSync('assets/'+folder).filter(f=>f.endsWith('.svg'))) {
    const name=folder+'/'+path.basename(f,'.svg')
    const width=Number(fs.readFileSync('assets/'+folder+'/'+f,'utf8').match(/viewBox="0 0 (\d+)/)?.[1])
    const sizes=folder==='applications'?[width,width*2]:[128,256,512,1024]
    for (const size of sizes) png(name,name+'-'+size,size)
  }
}
