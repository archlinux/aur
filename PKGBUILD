# Maintainer: Andy Alt <arch_stanton5995 at proton dot me>

pkgbase=canfigger
pkgname=('canfigger' 'canfigger-docs')
pkgver=0.3.3
pkgrel=1
pkgdesc="Lightweight configuration file parser library with XDG path helpers"
arch=('x86_64')
url="https://andy5995.github.io/canfigger/"
license=('MIT')
makedepends=(
  'doxygen'
  'meson'
)

source=("https://github.com/andy5995/${pkgbase}/releases/download/v${pkgver}/${pkgbase}-${pkgver}.tar.xz")
sha256sums=('0e129328a76a793842a0c3bd213fb6bf21d2e319bb34ffd947f859f77abd6d06')

build() {
  arch-meson "${pkgbase}-${pkgver}" build -Dgen_docs=true
  meson compile -C build
  meson compile -C build docs
}

check() {
  meson test -C build --print-errorlogs
}

package_canfigger() {
  depends=('glibc')
  provides=('libcanfigger.so')

  DESTDIR="${pkgdir}" meson install -C build
  rm -f "${pkgdir}/usr/share/doc/${pkgbase}/LICENSE"
  install -Dm 644 "${pkgbase}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/canfigger"
}

package_canfigger-docs() {
  pkgdesc="HTML API documentation for canfigger"
  arch=('any')
  install -d "${pkgdir}/usr/share/doc/${pkgbase}/html"
  cp -R "${srcdir}/build/html/." "${pkgdir}/usr/share/doc/${pkgbase}/html"
  install -Dm 644 "${pkgbase}-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/canfigger-docs"
}
