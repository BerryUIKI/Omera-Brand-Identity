"""Pack original PNG bytes into multi-resolution Windows and macOS containers."""
from pathlib import Path
from struct import pack
import sys
from PIL import Image

root = Path(sys.argv[1])
sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
offset = 6 + 16 * len(sizes)
header = pack('<HHH', 0, 1, len(sizes))
payload = b''
for n in sizes:
    data = (root / f'png/windows/{n}.png').read_bytes()
    header += pack('<BBBBHHII', n % 256, n % 256, 0, 0, 1, 32, len(data), offset)
    payload += data
    offset += len(data)
ico = root / 'Omera.ico'
ico.write_bytes(header + payload)
assert Image.open(ico).ico.sizes() == {(n,n) for n in sizes}

payload = b''
for tag, n in zip('p4 p5 p6 07 08 09 10 11 12 13 14'.split(),
                  [16,32,48,128,256,512,1024,32,64,256,512]):
    data = (root / f'png/macos/{n}.png').read_bytes()
    payload += b'ic' + tag.encode() + pack('>I', len(data)+8) + data
icns = root / 'Omera.icns'
icns.write_bytes(b'icns' + pack('>I',len(payload)+8) + payload)
assert Image.open(icns).size == (1024,1024)
