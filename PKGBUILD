# Maintainer: mk_root
pkgname=pingboard
pkgver=1.1.0
pkgrel=1
pkgdesc="Host monitor (ping, HTTP/HTTPS, TCP port, DNS) with console and graphical interfaces"
arch=('any')
url="https://github.com/make-root/pingboard"
license=('GPL-3.0-or-later')
depends=('python>=3.12' 'tk' 'iputils' 'hicolor-icon-theme')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('libnotify: desktop notifications'
            'pipewire-audio: sounds of notifications'
            'libpulse: sounds of notifications'
            'alsa-utils: sounds of notifications')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('37a27a6c3dcf33ed9e38adf1f1065a5d61ae08a7dd44a4c4a1e35a6cd804d0e6')

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 packaging/linux/pingboard.desktop "$pkgdir/usr/share/applications/pingboard.desktop"
  install -Dm644 packaging/linux/pingboard.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/pingboard.svg"
}
