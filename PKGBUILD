# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=boca-git
pkgver=1.0.7.r103.g584219f
pkgrel=1
epoch=2
pkgdesc="A component library used by the fre:ac audio converter"
arch=('x86_64')
url="https://github.com/enzo1982/BoCA"
license=('GPL-2.0-or-later')
depends=(
  'alsa-lib'
  'expat'
  'libcdio'
  'libcdio-paranoia'
  'libpulse'
  'smooth-git'
  'uriparser'
  'zlib'
)
makedepends=(
  'cmake'
  'git'
)
provides=("${pkgname%-git}" 'libboca-1.0.so' 'freac_cdk')
conflicts=("${pkgname%-git}" 'freac_cdk')
source=('git+https://github.com/enzo1982/BoCA.git')
sha256sums=('SKIP')

pkgver() {
  cd BoCA
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd BoCA
  find . -type f -exec sed -i 's|/usr/local|/usr|g' {} \;
}

build() {
  local cmake_options=(
    -B build
    -S BoCA
    -W no-author
    -D CMAKE_BUILD_TYPE='RelWithDebInfo'
    -D CMAKE_INSTALL_PREFIX='/usr'
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
