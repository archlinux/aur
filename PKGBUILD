# Maintainer: Gijs Vermeulen <gijsvrm at gmail dot com>
# Contributor: Maxime Gauduin <alucryd@archlinux.org>
# Contributor: Colm Hickey <colmohici@gmail.com>
# Contributor: Kyle Keen <keenerd@gmail.com>

pkgname=lib32-zeromq
pkgver=4.3.5
pkgrel=3
pkgdesc='Fast messaging system built on sockets. C and C++ bindings. aka 0MQ, ZMQ. (32-bit)'
arch=(x86_64)
url='http://www.zeromq.org'
license=(MPL-2.0)
# zeromq also has util-linux, which libzmq does not use
depends=(
  lib32-glibc
  lib32-gnutls
  lib32-libsodium
  lib32-libpgm
  lib32-gcc-libs
  "zeromq>=$pkgver"
)
makedepends=(
  git
  cmake
)
# zeromq's optional cppzmq is left out, it only has headers
provides=(libzmq.so)
# zeromq does not check the tag's signature
source=(
  "$pkgname::git+https://github.com/zeromq/libzmq?signed#tag=v$pkgver"
)
sha512sums=('9e9df568ecffa2fd2d5e01860d3ac66e4826a15c1d32b9844382dd7a5ec03062d84480e1607d16a0b55a93f012bc479d16df211665b9b75e8b2bbefc52dab859')
b2sums=('877078b6bf0a43a2394cb80201de24b9434be033e41a2e6523cda4c10dc3a09d0968e4b3bc889341d64d915659548fac1488e90ebd0dad00a7a37e7d27e5ad7e')
validpgpkeys=('A9EA9081724FFAE0484C35A1A81CEA22BC8C7E2E') # Luca Boccassi <luca.boccassi@gmail.com>

build() {
  export CC='gcc -m32'
  export CXX='g++ -m32'
  export PKG_CONFIG=i686-pc-linux-gnu-pkg-config
  # assertions use __FILE__, which would embed $srcdir in the library
  export CXXFLAGS+=" -fmacro-prefix-map=$srcdir=."

  # WITH_LIBBSD: only used for strlcpy, which glibc has
  local cmake_options=(
    -S "$pkgname"
    -B build
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
    -D CMAKE_INSTALL_LIBDIR=lib32
    -D CMAKE_CURRENT_BINARY_DIR=/usr
    -D CMAKE_POLICY_VERSION_MINIMUM=3.5
    -D BUILD_SHARED=ON
    -D BUILD_STATIC=OFF
    -D ENABLE_CPACK=OFF
    -D ZMQ_BUILD_TESTS=ON
    -D WITH_OPENPGM=ON
    -D OPENPGM_PKGCONFIG_NAME=openpgm-5.3
    -D WITH_LIBBSD=OFF
    -D WITH_LIBSODIUM=ON
    -D ENABLE_CURVE=ON
    -D WITH_DOC=OFF
    -W no-dev
  )

  cmake "${cmake_options[@]}"

  cmake --build build
}

check() {
  # -j1: due to segfaults when running simultaneous tests
  ctest \
    --test-dir build \
    --output-on-failure \
    -j1 \
    -E "test_(diffserv|zmq|ppoll_fd|zmq_poll_fd|connect_rid|heartbeats|radio_dish)"
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  # provided by zeromq
  rm -r "$pkgdir"/usr/{bin,include,share}
}
