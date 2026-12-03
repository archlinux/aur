# Maintainer: levinion <https://github.com/levinion>
pkgname=gritty-bin
pkgver=2026.12.3.4
pkgrel=1
pkgdesc="CPU-rendered terminal emulator for tmux on Linux and macOS"
arch=('x86_64' 'aarch64')
url='https://github.com/levinion/gritty'
conflicts=('gritty-git')
license=('GPL-3.0-only')
depends=(
  'pixman'
  'freetype2'
  'harfbuzz'
  'libutf8proc'
  'libpng'
  'zlib'
  'wayland'
  'libxkbcommon'
  'fontconfig'
)
makedepends=(
  'meson'
  'ninja'
  'pkgconf'
  'xsimd'
  'wayland-protocols'
)
checkdepends=('doctest' 'tmux' 'ttf-dejavu')
source=("gritty-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7dc80355372d0fbfd50ea934dccea9178a446f174743eaf7c656c08b221f2846')

build() {
  arch-meson "gritty-${pkgver}" build -Dtests=true
  meson compile -C build
}

check() {
  GRITTY_TEST_FONT=/usr/share/fonts/TTF/DejaVuSansMono.ttf \
    meson test -C build --print-errorlogs
}

package() {
  DESTDIR="${pkgdir}" meson install -C build
  install -Dm644 "gritty-${pkgver}/packaging/linux/gritty.desktop" \
    "${pkgdir}/usr/share/applications/gritty.desktop"
  if [[ -f "gritty-${pkgver}/LICENSE" ]]; then
    install -Dm644 "gritty-${pkgver}/LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}
