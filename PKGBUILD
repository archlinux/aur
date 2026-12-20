# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=scantpaper
pkgver=4.2.0
pkgrel=1
pkgdesc="Scan paper documents and save them as searchable PDF or DjVu files"
arch=('any')
url="https://github.com/carygravel/scantpaper"
license=('GPL-3.0-only')
depends=('file' 'gtk4' 'hicolor-icon-theme' 'imagemagick' 'img2pdf' 'librsvg' 'libtiff' 'ocrmypdf'
         'poppler' 'python' 'python-cairo' 'python-gobject' 'python-pikepdf' 'python-pillow'
         'python-python-iso639' 'python-sane' 'python-tesserocr' 'python-typing_extensions' 'sane')
makedepends=('appstream' 'gettext' 'help2man' 'pandoc-cli' 'python-build' 'python-installer'
             'python-polib' 'python-setuptools' 'python-wheel')
optdepends=('djvulibre: save DjVu files'
            'jbig2enc: smaller black and white PDF files'
            'qpdf: encrypt PDF files'
            'unpaper: clean up scanned pages'
            'xdg-utils: send documents by email')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('2a182aca405a47383aa1e72a877d77270fd74103592d1b7f6c8847002c450132')

build() {
  cd "${pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
  PYTHONPATH=src python dev/generate_pot.py
  python dev/compile_mo.py --src po --out locale --domain scantpaper \
    --approvals po/approvals --pot po/scantpaper/scantpaper.pot --report translation-report.json
  python dev/join_metadata.py --mo locale --out-dir generated
  pandoc README.md -o documentation.html
  python dev/strip_remote_images.py documentation.html
  # help2man names the page after the program it runs.
  printf '#!/bin/sh\nPYTHONPATH=src exec python -m scantpaper.app "$@"\n' > ../scantpaper
  chmod +x ../scantpaper
  help2man --no-info --name='a GUI to produce PDFs or DjVus from scanned documents' \
    --version-string="${pkgver}" --output=scantpaper.1 ../scantpaper
}

package() {
  cd "${pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -dm755 "${pkgdir}/usr/share/icons"
  cp -r --no-preserve=ownership locale "${pkgdir}/usr/share/locale"
  cp -r --no-preserve=ownership src/scantpaper/icons/* "${pkgdir}/usr/share/icons/"
  install -Dm644 generated/org.scantpaper.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 generated/org.scantpaper.desktop.metainfo.xml -t "${pkgdir}/usr/share/metainfo"
  install -Dm644 scantpaper.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 README.md documentation.html -t "${pkgdir}/usr/share/doc/${pkgname}"
}
