# Maintainer: Burek <zaludjenik@hotmail.com>
#
# Native Linux port of Decker, the cyberpunk hacking RPG by Shawn Overcash
# (2001-2004; https://sourceforge.net/projects/decker/), with the bug fixes and
# gameplay changes by palparepa from Web Decker
# (https://palparepa.github.io/decker/, https://github.com/palparepa).
# All credit for the game goes to Shawn Overcash, and for the fixes and
# changes to palparepa.
#
# The game installs as "decker" (/usr/bin/decker), so it conflicts with the
# AUR's decker / decker-bin, a different program of the same name.

pkgname=decker-linux
pkgver=1.12.2
pkgrel=1
pkgdesc="Shawn Overcash's cyberpunk hacking RPG Decker, native port with palparepa's fixes and changes"
url='https://github.com/BurekOne/decker-linux'
arch=('x86_64' 'aarch64')
license=('GPL-3.0-or-later')
depends=('sdl2' 'sdl2_ttf' 'sdl2_mixer' 'fontconfig' 'ttf-liberation' 'xdg-utils' 'gcc-libs' 'glibc')
makedepends=('python')
conflicts=('decker' 'decker-overcash')
replaces=('decker-overcash')
source=("decker-linux-$pkgver.tar.gz::https://github.com/BurekOne/decker-linux/releases/download/v$pkgver/decker-linux-$pkgver.tar.gz")
sha256sums=('c57d85ef30e0f10d0691299d34fe6890f6f52cd304d9317f746fdbb1e86f9c24')

build() {
    cd "decker-linux-$pkgver"
    make PREFIX=/usr
}

package() {
    cd "decker-linux-$pkgver"
    make install DESTDIR="$pkgdir" PREFIX=/usr
}
