# Maintainer: sfslinux <sfslinux@gmail.com>
pkgname=emoji-picker-git
pkgver=1.4.1.r2.gc5f00c7
pkgrel=1
pkgdesc='Pick an emoji (skin tones, search, any emoji font): copy it, type it or print it'
arch=('x86_64')
url='https://github.com/sfs-pra/emoji-picker'
license=('GPL-2.0-or-later')
depends=('fontconfig' 'glib2' 'glibc' 'gtk3' 'pango')
makedepends=('git')
optdepends=('noto-fonts-emoji: an emoji font'
            'ttf-twemoji: another emoji font'
            'xdotool: --type on X11'
            'wtype: --type on Wayland')
provides=('emoji-picker')
conflicts=('emoji-picker')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd $pkgname
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  make -C $pkgname
}

package() {
  make -C $pkgname DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 $pkgname/README.md "$pkgdir/usr/share/doc/${pkgname%-git}/README.md"
}
