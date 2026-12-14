# Maintainer: Oliver Schönrock <oliver@schonrocks.com>

pkgname=mtop-memory
_upstream=mtop
pkgver=0.1.2
pkgrel=1
pkgdesc="Interactive, lightweight Linux process memory monitor using PSS accounting"
keywords=('process' 'memory' 'monitor' 'system' 'terminal' 'tui' 'top' 'linux' 'ps_mem')
arch=('x86_64')
url="https://github.com/oschonrock/mtop"
license=('MIT')

depends=()
makedepends=('cmake' 'gcc')

source=(
  "$_upstream-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"

  "cli11-2.6.2.tar.gz::https://github.com/CLIUtils/CLI11/archive/refs/tags/v2.6.2.tar.gz"
  "fmt-12.1.0.tar.gz::https://github.com/fmtlib/fmt/archive/refs/tags/12.1.0.tar.gz"
  "unordered_dense-4.8.1.tar.gz::https://github.com/martinus/unordered_dense/archive/refs/tags/v4.8.1.tar.gz"
  "termbox2-2.5.0.tar.gz::https://github.com/termbox/termbox2/archive/refs/tags/v2.5.0.tar.gz"
)

sha256sums=('98c293dddbeb4e898e17138d4343d71c6438038779bed49d4289a60d3e7e3e48'
            'c6ea6b2e5608b3ea8617999bd5f47420c71b2ebdb8dc4767c1034d1da5785711'
            'ea7de4299689e12b6dddd392f9896f08fb0777ac7168897a244a6d6085043fea'
            '9f7202ec6d8353932ef865d33f5872e4b7a1356e9032da7cd09c3a0c5bb2b7de'
            '1d7a9811060e3673be417019007acbf4e2575734b6f95baaf6e8aed27f06c65a')

build() {
  cmake -B build -S "$_upstream-$pkgver" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
    -DFETCHCONTENT_SOURCE_DIR_CLI11="$srcdir/CLI11-2.6.2" \
    -DFETCHCONTENT_SOURCE_DIR_FMT="$srcdir/fmt-12.1.0" \
    -DFETCHCONTENT_SOURCE_DIR_UNORDERED_DENSE="$srcdir/unordered_dense-4.8.1" \
    -DFETCHCONTENT_SOURCE_DIR_TERMBOX2_SRC="$srcdir/termbox2-2.5.0" \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON

  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install "$srcdir/build"
  install -Dm644 "$srcdir/$_upstream-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
