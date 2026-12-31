"""Build and verify a release in a fresh staging directory."""
import csv
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
import zipfile

import fitz
from PIL import Image

dest = Path(sys.argv[1]).resolve()
dest.mkdir(exist_ok=True, parents=True)
stem = 'Omera-Brand-Identity-1.0'
pdf = Path(stem+'.pdf')
with fitz.open(pdf) as book:
    assert len(book) == 16
    for page in book:
        assert page.rect.width > page.rect.height
        assert 'BERRYUIKI' in page.get_text()
        assert all(0 <= x and 0 <= y and u <= page.rect.width and v <= page.rect.height
                   for x,y,u,v,*_ in page.get_text('words'))

with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    subprocess.run(['node','tools/export.cjs',tmp],check=True)
    subprocess.run([sys.executable,'tools/icons.py',tmp],check=True)
    for group in ['f1','w6','credits','graphics','icons','applications']:
        for file in (Path('assets')/group).iterdir():
            if file.suffix not in ['.svg','.txt']:
                continue
            (root/file).parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(file,root/file)
    for pattern in ['tokens/*.csv','tokens/colors.*','guide/fonts/*.ttf','guide/fonts/*-OFL.txt',
                    'guide/index.html','docs/HANDOFF.md','docs/TYPOGRAPHY.md','docs/LAYOUT.md',
                    'docs/COLOR.md',pdf.name]:
        for file in Path().glob(pattern):
            (root/file).parent.mkdir(exist_ok=True,parents=True)
            shutil.copyfile(file,root/file)
    for file in root.rglob('*.svg'):
        ET.parse(file)
    for file in root.rglob('*.png'):
        with Image.open(file) as im:
            assert im.width == int(file.stem.split('-')[-1]) and im.getbbox()
            im.load()
    assert len(list(root.rglob('*.svg'))) == 27
    assert len(list(root.rglob('*.png'))) == 118
    with (root/'tokens/contrast.csv').open() as fp:
        tests=[r for r in csv.DictReader(fp) if r['set']=='proposed']
        assert len(tests)==158 and all(r['result']=='PASS' for r in tests)
    manifest = {str(f.relative_to(root)):dict(bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
                for f in sorted(root.rglob('*')) if f.is_file()}
    (root/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    archive = dest/(stem+'.zip')
    with zipfile.ZipFile(archive,'w') as z:
        for name in [*manifest,'manifest.json']:
            z.writestr(zipfile.ZipInfo(name), (root/name).read_bytes(),zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        for name,entry in manifest.items():
            assert hashlib.sha256(z.read(name)).hexdigest()==entry['sha256']
    shutil.copyfile(pdf,dest/pdf.name)
    shutil.copyfile(root/'manifest.json',dest/'manifest.json')
    (dest/'SHA256SUMS').write_text(''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+f.name+'\n'
                                           for f in [archive,dest/pdf.name,dest/'manifest.json']))
    print(len(manifest),'verified files')
