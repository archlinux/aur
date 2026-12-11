# Maintainer: Jürg Rechsteiner <info@computer-experte.ch>
pkgname=virenscan
pkgver=2.0.1
pkgrel=2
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
# Hinweis: Das GitHub-Archiv enthält kein tests/-Verzeichnis, daher gibt es hier kein check().
# Quelle: Tag v$pkgver auf GitHub (Repo = Paketname). Das Tag muss vor "updpkgsums" existieren.
source=("$pkgname-$pkgver.tar.gz::https://github.com/wergosam/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e51a6bb3817a596813ab4330baf80162f950fe861c7fec4250d81ca016a6b726')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  # Menüeintrag, Icon, AppStream-Metainfo und Rechtsklick-Menü (Dolphin, Nemo)
  make install-data DESTDIR="$pkgdir" PREFIX=/usr
  # Dokumentation (DE/EN)
  for doc in README.md MANUAL.md ANLEITUNG.md; do
    if [[ -f $doc ]]; then
      install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" "$doc"
    fi
  done
  # GPL-3.0-only ist eine allgemeine Lizenz: Arch liefert den Text im Paket "licenses".
}
