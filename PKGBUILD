# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=smooth-git
pkgver=0.9.10.r104.gf8b7d44
pkgrel=1
pkgdesc="An object oriented C++ class library"
arch=('x86_64')
url="http://www.smooth-project.org"
license=('Artistic-2.0')
depends=(
  'bzip2'
  'curl'
  'fribidi'
  'gtk3'
  'libcpuid'
  'libiconv'
  'libdecor'
  'libjpeg-turbo'
  'libpng'
  'libwebp'
  'libxkbcommon'
  'libxml2'
  'wayland'
  'zlib'
)
makedepends=(
  'cmake'
  'git'
  'wayland-protocols'
)
provides=("${pkgname%-git}" 'libsmooth-0.9.so')
conflicts=("${pkgname%-git}")
source=('git+https://github.com/enzo1982/smooth.git')
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  local cmake_options=(
    -B build
    -S "${pkgname%-git}"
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
