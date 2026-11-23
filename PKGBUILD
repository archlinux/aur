# Maintainer: KennyStier <https://github.com/KennyStier>
# Contributor: zkhr6
# Contributor: Michael DeGuzis <mdeguzis@gmail.com>
# Contributor: carstene1ns <url/mail: arch carsten-teibes de>
# Contributor: Eric Belanger <eric@archlinux.org>
# Contributor: pukyxd
# Contributor: Daenyth <Daenyth+Arch AT gmail DOT com>
# Contributor: Laurent Carlier <lordheavym@gmail.com>
# Contributor: Martchus <martchus@gmx.net>
#
# Builds the latest release of https://github.com/KennyStier/warmux
# (for the latest commit of the main branch, see warmux-git)

pkgname=warmux
pkgver=12.0.3
pkgrel=1
pkgdesc="Turn-based artillery game with free-software mascots (maintained fork, includes index/game servers)"
arch=('x86_64' 'aarch64')
url="https://github.com/KennyStier/warmux"
license=('GPL-2.0-or-later')
depends=('sdl2' 'sdl2_image' 'sdl2_gfx' 'sdl2_ttf' 'sdl2_mixer' 'sdl2_net'
         'curl' 'libxml2' 'libpng' 'libstdc++' 'glibc' 'hicolor-icon-theme')
makedepends=('autoconf' 'automake')
conflicts=('warmux-git' 'warmux-data')
source=("$pkgname-$pkgver.tar.gz::https://github.com/KennyStier/warmux/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('960cc24ca2543b9e37e1a9667617e90b073a8865a92889866db66f65b3a27154')

prepare() {
  cd "$pkgname-$pkgver"
  # Regenerate the build system with the installed autotools
  autoreconf -fi
}

build() {
  cd "$pkgname-$pkgver"
  # Clients find the lobby at index.warmux.net by default; to use another:
  #   --with-index-server=your.host[:9997]
  ./configure --prefix=/usr --enable-servers
  make
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
