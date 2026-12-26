# Maintainer: MDiaznf23 <muhammaddiaznurfarizki@gmail.com>
pkgname=yazna
pkgver=0.4.12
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
sha256sums=('4d1c79b712ba21f30c81eb7c3d56952a72cf814bf7a63922747cc2ba8e5d8465')

build() {
  cd "$pkgname"
  make
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
