# Maintainer: Raj-Jagadeesh-A-P <rajjagadeesh2006@gmail.com>
pkgname=aino
pkgver=0.2.0
pkgrel=1
pkgdesc="Standalone offline CLI converter for PDF, images, office docs, text and OCR"
arch=('any')
url="https://github.com/Raj-Jagadeesh-A-P/aino"
license=('GPL-3.0-or-later')
depends=(
  'python'
  'python-pymupdf'
  'python-pillow'
  'img2pdf'
  'python-reportlab'
  'python-markdown-it-py'
  'python-docx'
  'python-openpyxl'
)
optdepends=(
  'python-pptx: internal PPTX to PDF conversion (AUR)'
  'python-xhtml2pdf: internal Markdown/HTML/text to PDF conversion (AUR)'
  'python-pdf2docx: internal / high-fidelity PDF to DOCX (AUR)'
  'python-rapidocr-onnxruntime: internal OCR engine (AUR)'
  'poppler: external PDF utilities engine'
  'qpdf: external PDF split/rotate engine'
  'imagemagick: external image to PDF fallback'
  'ghostscript: PDF compression and strict PDF/A-2'
  'libreoffice-fresh: high-fidelity Office to PDF and PDF to DOCX'
  'tesseract: external OCR engine'
  'ocrmypdf: external PDF OCR engine'
  'pandoc-cli: external Markdown/HTML/text to PDF'
  'typst: default Pandoc PDF engine'
)
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2c2cd98adda7363501ef8d2a9c8470154c30b7a2f6120b4d726083524ae0e9b9')

package() {
  cd "$srcdir/aino-$pkgver"

  install -Dm755 aino.py "$pkgdir/usr/bin/aino"
  install -d "$pkgdir/usr/lib"
  cp -r aino "$pkgdir/usr/lib/aino"
  find "$pkgdir/usr/lib/aino" -type d -name __pycache__ -exec rm -rf {} +

  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 completions/aino.bash "$pkgdir/usr/share/bash-completion/completions/aino"
  install -Dm644 completions/aino.zsh "$pkgdir/usr/share/zsh/site-functions/_aino"
  install -Dm644 man/aino.1 "$pkgdir/usr/share/man/man1/aino.1"
}
