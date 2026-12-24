# Maintainer: fuan_k <rrkay@posteo.net>
# Contributor: libernux <dutchman55@gmx.com>
# Contributor: Jonny Gerold <jonny@fsk141.com>
# Contributor: Tetsumaki <http://goo.gl/YMBdA>

pkgname=flamerobin-git
pkgver=26.12.19.r0.g4149cdcd
pkgrel=1
pkgdesc='A tool to handle Firebird database management'
arch=('i686' 'x86_64')
url="http://www.flamerobin.org/"
license=('MIT')
depends=('wxwidgets-gtk3' 'libfbclient' 'boost-libs' 'curl')
makedepends=('git' 'cmake' 'boost' 'nlohmann-json')
provides=('flamerobin')
conflicts=('flamerobin')
source=("$pkgname"::'git+https://github.com/mariuz/flamerobin.git'
        'fb-cpp::git+https://github.com/asfernandes/fb-cpp.git')
md5sums=('SKIP' 'SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  git describe --long --tags | sed -r 's/^v//;s/([^-]*-g)/r\1/;s/-/./g'
}

prepare() {
  cd "$srcdir/$pkgname"
  git submodule init src/fb-cpp
  git config submodule.src/fb-cpp.url "$srcdir/fb-cpp"
  git -c protocol.file.allow=always submodule update src/fb-cpp
  git -C src/fb-cpp apply ../../ports/fb-cpp/fb-cpp-flamerobin.patch
}

build() {
  local upstream="$srcdir/$pkgname"
  cmake -S "$upstream/src/fb-cpp" -B "$srcdir/fb-cpp-build" \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$srcdir/fb-cpp-install" \
    -DCMAKE_TOOLCHAIN_FILE= -Dfirebird_DIR="$upstream/cmake" \
    -DBUILD_TESTING=OFF -DBUILD_SHARED_LIBS=OFF
  cmake --build "$srcdir/fb-cpp-build"
  cmake --install "$srcdir/fb-cpp-build"

  cmake -S "$upstream" -B "$srcdir/flamerobin-build" \
    -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr \
    -DENABLE_VCPKG=OFF -DBUILD_TESTING=OFF \
    -Dfirebird_DIR="$upstream/cmake" \
    -Dfb-cpp_DIR="$srcdir/fb-cpp-install/fb-cpp/cmake/fb-cpp"
  cmake --build "$srcdir/flamerobin-build" --target flamerobin
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/flamerobin-build"
}
