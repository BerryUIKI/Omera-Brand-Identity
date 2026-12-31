# Rebuild the kit

Run commands from the repository root with Node, Python and Pillow 11.3.0, PyMuPDF 1.26.5 and @resvg/resvg-js 2.6.2 available. Install dependencies outside the repository and set NODE_PATH to that node_modules folder. The SVG masters are the editable artwork.

1. Run `python3 guide/book.py`. Print guide/index.html from Chrome with CSS page size, background graphics and no browser margins, headers or footers. Save as Omera-Brand-Identity-1.0.pdf. Inspect all pages.
2. Run `python3 tools/bundle.py /path/to/output` without Python optimization. The script renders the allowlisted masters, packs multi-resolution icons, validates output and generates the ZIP and hashes.
3. From the output directory run `shasum -a 256 -c SHA256SUMS`. On macOS unpack Omera.icns with iconutil and inspect the representations.
