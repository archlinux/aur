# Maintainer: Ian Vidricksen <luftwafflez09 at gmail dot com>

pkgname=recast
pkgver=0.1.0
pkgrel=1
pkgdesc='Qt front end for FFmpeg: convert, trim, make GIFs, extract audio, merge and subtitle media'
arch=('x86_64' 'aarch64')
url='https://github.com/luftwafflezz/recast'
license=('MIT')
# namcap can't see these two: Recast runs ffmpeg and ffprobe as programs, and
# Qt loads qt6-svg as a plugin to draw the SVG icons.
depends=('ffmpeg' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libstdc++' 'qt6-base' 'qt6-svg')
makedepends=('cmake' 'ninja')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('60dfd0bf4beced6c96b63b4b84f60804349df6b0cf09e52d3c4748aa6d43b0e5')

build() {
  cmake -B build -S "$pkgname-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev
  cmake --build build
}

check() {
  # The unit tests need neither FFmpeg nor a display. The other suites run
  # real FFmpeg jobs for several minutes; run them with
  # `ctest --test-dir build` in a checkout if you want them.
  ctest --test-dir build --output-on-failure -R '^units$'
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
