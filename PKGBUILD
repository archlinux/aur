# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: clove3am (aka: Caltlgin) <clove.dev.mailbox.org>

pkgname='netsleuth'
pkgver=1.2.0
pkgrel=1
pkgdesc='Simple utility for calculating and analyzing IP subnet values'
arch=('x86_64')
url='https://github.com/vmkspv/netsleuth'
license=('GPL-3.0-or-later')
depends=(
  'gtk4'
  'glib2'
  'hicolor-icon-theme'
  'libadwaita'
  'python'
  'python-gobject'
)
makedepends=(
  'blueprint-compiler'
  'meson'
  'cargo'
)

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('e13a7e26bdc685005133ed90b57181240dab6759a40628666932215e1108dee8')

build() {
  cd "${pkgname}-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable

  arch-meson build
  meson compile -C build
}

package() {
  cd "${pkgname}-${pkgver}"
  meson install -C build --no-rebuild --destdir "${pkgdir}"
  install -Dm644 'README.md' -t "${pkgdir}/usr/share/doc/${pkgname}"
}

