# Maintainer: Davide Gerhard <rainbow@irh.it>

pkgname=freedv-gui
pkgver=3.0.0
pkgrel=1
pkgdesc="Digital Voice for Radio Amateurs"
arch=('x86_64' 'aarch64')
license=('LGPL-2.1-or-later')
url="https://freedv.org/"
depends=('freedv-backend' 'libpulse' 'hamlib' 'wxwidgets-gtk3' 'speex' 'libao' 'gsm' 'libsndfile' 'sox')
optdepends=('rtkit: enable real-time threading')
makedepends=('cmake')
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/drowe67/$pkgname/archive/refs/tags/v$pkgver.tar.gz"
)
sha512sums=('66c45d6fdf2ab7cbaed2419f21a4e9aade23d4ada9b5c4fc58740916ecf538a812c631ac5de3bd8018f51ffa873d0374495bd505bf1d2cb7ff7a0e466e179ba8')

build() {
  cmake -B build -S "$pkgname-$pkgver" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DUSE_STATIC_DEPS=FALSE \
    -DFREEDV_SYSTEM_DEPS=TRUE \
    -DUSE_NATIVE_AUDIO=TRUE \

  make -C build
}

package() {
  make -C build DESTDIR="$pkgdir" install
}
