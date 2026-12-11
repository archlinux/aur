# Maintainer: Jürg Rechsteiner <info@computer-experte.ch>
pkgname=virenscan
pkgver=2.0.0
pkgrel=1
pkgdesc='Graphical front end for ClamAV (PyQt6)'
arch=('any')
url='https://computer-experte.ch'
license=('GPL-3.0-only')
depends=('python' 'python-pyqt6' 'qt6-svg' 'clamav')
makedepends=('make' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('polkit: password prompt for updates and system-wide scans (pkexec)'
            'libnotify: desktop notification after scans'
            'xdg-utils: open the quarantine folder in the file manager'
            'cronie: scheduled scans on systems without systemd'
            'msmtp-mta: e-mail reports for scheduled scans (any sendmail provider works)')
# Quelle: Tag v$pkgver auf GitHub (Repo = Paketname). Das Tag muss vor "updpkgsums" existieren.
source=("$pkgname-$pkgver.tar.gz::https://github.com/wergosam/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('af993337a9447712f5c9533893e9b61ed886eb5cc6839a0dd38a59a90ce6f653')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname-$pkgver"
  # Nur Logik-Tests (Attrappen statt GUI); die GUI-Smoke-Tests brauchen ein Display.
  VIRENSCAN_TEST_STUBS=1 python -m unittest discover -s tests -t .
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  # Menüeintrag, Icon, AppStream-Metainfo und Rechtsklick-Menü (Dolphin, Nemo)
  make install-data DESTDIR="$pkgdir" PREFIX=/usr
  # Dokumentation (DE/EN)
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md MANUAL.md ANLEITUNG.md
  # GPL-3.0-only ist eine allgemeine Lizenz: Arch liefert den Text im Paket "licenses".
}
