# Maintainer: Yukari Chiba <i@0x7f.cc>

pkgname=d-modem-git
pkgver=1.0.0.r1282.g8e7ec95
pkgrel=1
pkgdesc="Open V.92 softmodem suite: dmodemd, dmodem-ari, dmodem-capid and libdmodem (git)"
arch=('x86_64')
url="https://github.com/D-Modem/D-Modem"
license=('AGPL-3.0-only' 'BSD-3-Clause' 'Unicode-3.0')
depends=('glibc' 'gcc-libs' 'openssl' 'alsa-lib' 'libusb' 'python')
makedepends=('clang' 'cmake' 'ninja' 'git' 'pkgconf')
checkdepends=('gtest' 'libtiff')
optdepends=(
  'systemd: for dmodem-ari.service'
)
provides=('dmodem')
conflicts=('dmodem')
options=('staticlibs')

_re_tag=v4.13.0-dmodem.2
_re_dir=4.13.0-dmodem.2

source=(
  "D-Modem::git+https://github.com/D-Modem/D-Modem.git#branch=main"
  "re-${_re_tag}.tar.gz::https://github.com/D-Modem/re/archive/refs/tags/${_re_tag}.tar.gz"
  "LICENSE.smartlink"
  "LICENSE.unicode"
)
sha256sums=(
  'SKIP'
  'c377e5103b39ecf75f679ad12d8fe5a95aed00ea337614447fb2fdf2e7380e57'
  '5ad6dcd5fd70e29d92bb43ff2a65b3546c351af87dd3d975f9225ffaaec42ac2'
  'c684845ee392d3d12dbb20c8afa6425500507604906d183ce56da54a53b78534'
)

pkgver() {
  cd "${srcdir}/D-Modem"
  printf '1.0.0.r%s.g%s' \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${srcdir}"

  # use pinned libre
  mkdir -p build/_deps
  rm -rf build/_deps/libre-src
  cp -a "${srcdir}/re-${_re_dir}" build/_deps/libre-src
  printf '%s' "https://github.com/D-Modem/re.git ${_re_tag}" \
    > build/_deps/libre-src/.dmodem-fetched

  cmake -S "${srcdir}/D-Modem" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_INSTALL_SBINDIR=bin \
    -DDMODEM_CRYPTO=openssl \
    -DDMODEM_LIBRE=fetch \
    -DDMODEM_EMBED=OFF \
    -DDMODEM_TESTS=ON \
    -DDMODEM_ASTERISK=OFF \
    -DDMODEM_FREESWITCH=OFF \
    -DCMAKE_C_COMPILER=clang \
    -DCMAKE_CXX_COMPILER=clang++ \
    -Wno-dev
  cmake --build build
}

check() {
  # FIXME: upgrade spandsp
  cd "${srcdir}/build"
  ctest --output-on-failure -L quick
}

package() {
  cd "${srcdir}/build"
  DESTDIR="${pkgdir}" cmake --install . --component dmodemd
  DESTDIR="${pkgdir}" cmake --install . --component libdmodem
  DESTDIR="${pkgdir}" cmake --install . --component dmodem-ari
  DESTDIR="${pkgdir}" cmake --install . --component dmodem-capid

  install -Dm644 "${srcdir}/D-Modem/COPYING" \
    "${pkgdir}/usr/share/licenses/${pkgname}/COPYING"
  install -Dm644 "${srcdir}/D-Modem/LICENSING.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSING.md"
  install -Dm644 "${srcdir}/re-${_re_dir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.re"
  install -Dm644 "${srcdir}/LICENSE.smartlink" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.smartlink"
  install -Dm644 "${srcdir}/LICENSE.unicode" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.unicode"
  install -Dm644 "${srcdir}/D-Modem/frontend/asterisk/dmodem.conf.sample" \
    "${pkgdir}/usr/share/doc/${pkgname}/dmodem.conf.sample"
}
