# Maintainer: Burek <zaludjenik@hotmail.com>
#
# Native Linux port of Decker, the cyberpunk hacking RPG by Shawn Overcash
# (2001-2004; https://sourceforge.net/projects/decker/), with the bug fixes and
# gameplay changes by palparepa from Web Decker
# (https://palparepa.github.io/decker/, https://github.com/palparepa).
# All credit for the game goes to Shawn Overcash, and for the fixes and
# changes to palparepa.
#
# The game installs as decker-overcash (binary, data and config folders),
# because "decker" on the AUR is a different program.

pkgname=decker-linux
pkgver=1.12
pkgrel=1
pkgdesc="Shawn Overcash's cyberpunk hacking RPG Decker, native port with palparepa's fixes and changes"
url='https://github.com/BurekOne/decker-linux'
arch=('x86_64' 'aarch64')
license=('GPL-3.0-or-later')
depends=('sdl2' 'sdl2_ttf' 'sdl2_mixer' 'fontconfig' 'ttf-liberation' 'xdg-utils' 'gcc-libs' 'glibc')
makedepends=('python')
conflicts=('decker-overcash')
replaces=('decker-overcash')
source=("decker-linux-$pkgver.tar.gz::https://github.com/BurekOne/decker-linux/releases/download/v$pkgver/decker-linux-$pkgver.tar.gz")
sha256sums=('e7a3bec4c811e6da1483f1c576cee9b5af467d90472416597fb2ffa2462119ac')

build() {
    cd "decker-linux-$pkgver"
    make
}

package() {
    cd "decker-linux-$pkgver"
    make install DESTDIR="$pkgdir" PREFIX=/usr
}
