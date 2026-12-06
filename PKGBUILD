# Maintainer: Jürg Rechsteiner <info@computer-experte.ch>
pkgname=druck-werkzeug
pkgver=1.4.1
pkgrel=2
pkgdesc='Druckprobleme unter Linux (CUPS) diagnostizieren und beheben – grafisch und auf der Konsole'
arch=('any')
url='https://github.com/wergosam/druck-werkzeug'
license=('GPL-3.0-or-later')
depends=('python' 'tk' 'cups' 'sudo')
optdepends=('cups-filters: Filtertest (cupsfilter)'
            'poppler: Auswertung des Filtertests (pdftoppm)'
            'avahi: Netzwerksuche nach Druckern'
            'nss-mdns: Netzwerknamen wie drucker.local'
            'ipp-usb: USB-Drucker treiberlos betreiben'
            'usbutils: USB-Drucker erkennen (lsusb)')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5956660dda7c18f1f8b203f1da2374c23f386794cee89fa0bdc0038295478554')

prepare() {
  # Schutz vor vergessenem Versionsabgleich: druck/__init__.py und pkgver müssen übereinstimmen
  local v
  v=$(sed -n 's/^__version__ = "\(.*\)"/\1/p' "$pkgname-$pkgver/druck/__init__.py")
  [[ "$v" == "$pkgver" ]] || { echo "Version in druck/__init__.py ($v) != pkgver ($pkgver)"; return 1; }
}

package() {
  cd "$pkgname-$pkgver"

  # Programm (inkl. Icons im Paketordner, die die Oberfläche selbst lädt)
  install -dm755 "$pkgdir/usr/lib/$pkgname"
  cp -r druck "$pkgdir/usr/lib/$pkgname/"
  find "$pkgdir/usr/lib/$pkgname" -name '__pycache__' -prune -exec rm -rf {} +
  python -m compileall -q -d "/usr/lib/$pkgname" "$pkgdir/usr/lib/$pkgname"

  # Starter
  install -Dm755 packaging/druck-werkzeug "$pkgdir/usr/bin/druck-werkzeug"

  # Menüeintrag + Symbol
  install -Dm644 packaging/druck-werkzeug.desktop \
    "$pkgdir/usr/share/applications/druck-werkzeug.desktop"
  install -Dm644 druck/druck-icon.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/druck-werkzeug.png"

  # Dokumentation und Lizenz
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 screenshots/*.webp -t "$pkgdir/usr/share/doc/$pkgname/screenshots/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
