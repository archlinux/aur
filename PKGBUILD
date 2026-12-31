# Maintainer: Chris <goabonga@pm.me>

pkgname=session-gpd
pkgver=0.1.0
pkgrel=1
pkgdesc='Kiosk terminal session: cage running foot and tmux'
arch=('any')
url='https://github.com/goabonga/session-gpd'
license=('MIT')
depends=('cage' 'foot' 'tmux' 'wlr-randr' 'bash' 'openssh')
optdepends=('ttf-meslo-nerd: the Nerd Font named by the packaged foot.ini'
            'keyd: applications menu on a long press on Super'
            'iwd: Wi-Fi menu'
            'openvpn: VPN menu'
            'bluetooth-gpd: Bluetooth item of the session menu'
            'mixer-gpd: Mixer item of the session menu and volume in the status line'
            'alsa-utils: volume in the status line')
backup=('etc/session-gpd.conf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# First release: run updpkgsums once v$pkgver is published on GitHub.
sha256sums=('957a69f714f26efc77a291e88b4ae614fd62812e025ba28a3eb4ac7bcf5fa3a0')

build() {
  cd "$pkgname-$pkgver"
  # The installation paths are written into the files at build time.
  make PREFIX=/usr SYSCONFDIR=/etc all
}

check() {
  cd "$pkgname-$pkgver"
  make test
}

package() {
  cd "$pkgname-$pkgver"
  make install DESTDIR="$pkgdir" PREFIX=/usr SYSCONFDIR=/etc
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
