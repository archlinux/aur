# Maintainer: MDiaznf23 <muhammaddiaznurfarizki@gmail.com>
pkgname=yazna
pkgver=0.4.9
pkgrel=1
pkgdesc='Lightweight desktop shell toolkit for X11, written in C and scripted in Lua'
arch=('x86_64')
url='https://github.com/MDiaznf23/yazna'
license=('MIT AND Apache-2.0')
depends=('cairo' 'dbus' 'glib2' 'glibc' 'libjpeg-turbo' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'luajit' 'pam' 'pango')
makedepends=('git')
optdepends=('librsvg: SVG icons'
            'libpulse: volume control'
            'papirus-icon-theme: application icons')
source=("git+$url.git#tag=v$pkgver")
sha256sums=('a3e17a7523b911e199605fea563171720b501fbd98c951a1a044d84efc11d1f8')

build() {
  cd "$pkgname"
  make
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
