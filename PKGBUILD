# Maintainer: mk_root
pkgname=pingboard
pkgver=1.4.0
pkgrel=1
pkgdesc="Host monitor (ping, HTTP/HTTPS, TCP port, DNS) with console and graphical interfaces"
arch=('any')
url="https://github.com/make-root/pingboard"
license=('GPL-3.0-or-later')
depends=('python>=3.12' 'tk' 'iputils' 'hicolor-icon-theme')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
optdepends=('python-pystray: icon in the system tray'
            'libayatana-appindicator: icon in the tray of KDE, GNOME and other new desktops'
            'tmux: start with the system without a desktop'
            'libnotify: desktop notifications'
            'pipewire-audio: sounds of notifications'
            'libpulse: sounds of notifications'
            'alsa-utils: sounds of notifications')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('5661b832f60699c462f86f978777cfd6d0fb3113740311c748f233550d06e308')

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
