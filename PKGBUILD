# Maintainer: Andy Alt <arch_stanton5995 at proton.me>

pkgname=dealers-choice
pkgver=0.0.16
pkgrel=1
pkgdesc="Online Multiplayer Stud and Draw Poker, Texas Hold'em and Omaha"
arch=('x86_64')
url="https://github.com/Dealer-s-Choice/dealers-choice"
license=('MIT')
depends=(
  'canfigger'
  'glibc'
  'hicolor-icon-theme'
  'libsodium'
  'pcg-c'
  'protobuf-c'
  'sdl2'
  'sdl2_image'
  'sdl2_ttf'
)
makedepends=(
  'meson'
  'ninja'
)

source=("https://github.com/Dealer-s-Choice/${pkgname}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.xz")
sha256sums=('f65071c2280fca7d514f9d3655cc9e2174259b68d9f889ddd877876d579a6af6')

build() {
  arch-meson "${pkgname}-${pkgver}" build
  meson compile -C build
}

check() {
  # Only the fast tests, to keep the build short. The networked tests are
  # skipped.
  meson test -C build --no-rebuild --print-errorlogs --suite deckhandler --suite pokeval
  meson test -C build --no-rebuild --print-errorlogs \
    test_serialization test_get_next_player test_debug_print_cards \
    test_layout_cards test_no_peek test_rate_limit test_sodium_compat
}

package() {
  DESTDIR="${pkgdir}" meson install -C build
  install -Dm 644 "${pkgname}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  rm -f "${pkgdir}/usr/share/doc/${pkgname}/LICENSE"
}
