# Maintainer: Jan Bauerdick <code@janb209.de>

pkgname=wyrmclock
pkgver=1.0.1
pkgrel=1
pkgdesc='Simple timer with global shortcuts and racetime.gg race support'
arch=('x86_64')
url='https://github.com/janb209/wyrmclock'
license=('GPL-3.0-only AND Zlib AND OFL-1.1 AND CC0-1.0')
depends=(
  'curl'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxi'
  'sdl2-compat'
  'systemd-libs'
)
makedepends=(
  'cmake'
  'nlohmann-json'
)
optdepends=(
  'kdialog: ask for the race'
  'zenity: ask for the race'
  'xdg-desktop-portal: global shortcuts on Wayland, needs a backend with GlobalShortcuts support'
  'python-fonttools: create digits from a font with font_to_svg.py'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a0ca0fa8fa0c5f83f2602a73ebec6f1e364d17e0ac64d3731bcd68465b0f7469')

build() {
  cmake -S "$pkgname-$pkgver" -B build \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build

  cd "$pkgname-$pkgver"
  install -Dm755 tools/font_to_svg.py -t "$pkgdir/usr/share/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 resources/noto-sans_OFL.txt -t "$pkgdir/usr/share/licenses/$pkgname"
  sed -n '1,/\*\//p' third_party/nanosvg/nanosvg.h |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/nanosvg_LICENSE"
}
