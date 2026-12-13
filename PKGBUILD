# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: carstene1ns - https://git.io/ctPKG

pkgname=gtkhash-git
pkgver=2.0.r0.gd662dc7
pkgrel=1
pkgdesc="A cross-platform desktop utility for computing message digests or checksums"
arch=(x86_64 i686)
url="https://github.com/gtkhash/gtkhash"
license=(GPL-2.0-or-later)
depends=(
    dconf
    glib2
    glibc
    gtk3
    hicolor-icon-theme
    libb2
    libblake3
    libgcrypt
    xxhash
    zlib
    )
makedepends=(
    appstream
    git
    meson
    )
conflicts=(gtkhash)
provides=(gtkhash)
source=("git+https://github.com/gtkhash/gtkhash.git")
sha256sums=('SKIP')

pkgver() {
  cd gtkhash
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
_opts=(
    #--prefix=/usr
    #--disable-schemas-compile
    #--enable-gtkhash
    #--enable-linux-crypto
    #--enable-nettle
)

  arch-meson gtkhash build "${_opts[@]}"
  meson compile -C build

}

package() {
  meson install -C build --destdir "${pkgdir}"
}
