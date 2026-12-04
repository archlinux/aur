# Maintainer: Jürg Rechsteiner <info@computer-experte.ch>    # TODO: eintragen
pkgname=orphan-detector
pkgver=1.8.2
pkgrel=5
pkgdesc='Finds leftover folders of uninstalled programs in the home directory (PyQt6 GUI)'
arch=('any')
url='https://github.com/wergosam/orphan-detector'    # TODO: GitHub-Benutzer eintragen
license=('TODO')                                        # TODO: SPDX-Kennung deiner Lizenz, z. B. GPL-3.0-or-later oder MIT
depends=('python' 'python-pyqt6' 'hicolor-icon-theme')
optdepends=(
  'flatpak: detect leftover data of Flatpak apps'
  'snapd: detect leftover data of Snap apps'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('cde91e7bd0230b1b195072cb7e6b44dd190d5d1c5c9a97d5997dc77a0aae450a')

check() {
  cd "$pkgname-$pkgver"

  # Die Tests brauchen nur die Standardbibliothek, kein Netzwerk und
  # berühren nie das echte Home (eigene Temp-Verzeichnisse).
  python -m unittest discover -s tests -t .
}

package() {
  cd "$pkgname-$pkgver"

  # Programm samt Modulen: core/ und ui/ sind allgemeine Namen und kommen
  # deshalb nicht nach site-packages, sondern in ein eigenes Verzeichnis.
  install -d "$pkgdir/usr/lib/$pkgname"
  cp -r core ui "$pkgdir/usr/lib/$pkgname/"
  install -m644 orphan_detector.py trash.py restore.py "$pkgdir/usr/lib/$pkgname/"
  find "$pkgdir/usr/lib/$pkgname" -type d -name __pycache__ -prune -exec rm -rf {} +
  python -m compileall -q -d "/usr/lib/$pkgname" "$pkgdir/usr/lib/$pkgname"

  # Startbefehl und Menüeintrag
  install -Dm755 data/orphan-detector "$pkgdir/usr/bin/$pkgname"
  install -Dm644 data/orphan-detector.desktop "$pkgdir/usr/share/applications/$pkgname.desktop"

  # Icon (skalierbar und PNG in den üblichen Größen)
  install -Dm644 data/icons/orphan-detector.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/$pkgname.svg"
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "data/icons/hicolor/${size}x${size}/apps/$pkgname.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/$pkgname.png"
  done

  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

  if [ -f LICENSE ]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}
