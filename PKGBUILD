# Maintainer: MDiaznf23 <muhammaddiaznurfarizki@gmail.com>
pkgname=yazna
pkgver=0.4.8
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
sha256sums=('e5527ced983f5eeb77ee7d1521b45fcd87602e370d330f231ccaa0f7404e5853')

build() {
  cd "$pkgname"
  make
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
