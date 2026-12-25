# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: Eduardo Sánchez Muñoz

pkgname=dsf2flac-git
pkgver=r42.320c57c
pkgrel=2
pkgdesc="Tool for converting DSF to FLAC files."
arch=(x86_64 i686 pentium4 armv6h armv7h aarch64)
url="https://github.com/hank/dsf2flac"
license=(GPL-2.0-or-later)
depends=(
    boost-libs
    flac
    glibc
    id3lib
    libgcc
    libstdc++
    taglib
    )
makedepends=(
    boost
    cmake
    git
    )
source=("git+https://github.com/hank/dsf2flac.git")
sha256sums=('SKIP')

pkgver() {
  cd "dsf2flac"
  echo "r$(git rev-list --count HEAD).$(git rev-parse --short HEAD)"
}

prepare() {
  cd "dsf2flac"
  ./autogen.sh
}

build() {
  cd "dsf2flac"
  export LIBS=-lboost_timer
  ./configure --prefix=/usr
  make
}

package() {
  cd "dsf2flac"
  make DESTDIR="${pkgdir}" install
}
