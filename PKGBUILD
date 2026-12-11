# Maintainer: Igor Kalicinski <igorkalicinski@gmail.com>
# Updated by .github/workflows/release.yml: pkgver and sha256sums are filled in per release.
# One split package per extension listed in ../../ported. makedepends are also what CI installs.
pkgbase=aronnax-extensions
pkgname=(aronnax-fileroller)
pkgver=0.1.0
pkgrel=1
pkgdesc="Extensions for the Aronnax file manager"
arch=('x86_64')
url="https://github.com/hoxton314/aronnax-extensions"
license=('GPL-2.0-or-later')
makedepends=(
  'aronnax>=0.1.2'
  glib2
  meson
)
source=("${pkgbase}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgbase}-${pkgver}.tar.gz")
sha256sums=('71ec529c2924f173e73fcb42864f3979ae448fcba833ee13d3b7a301ac9132b6')

_extensions=(nemo-fileroller)

build() {
  local ext
  for ext in "${_extensions[@]}"; do
    arch-meson "${pkgbase}-${pkgver}/${ext}" "build-${ext}"
    meson compile -C "build-${ext}"
  done
}

package_aronnax-fileroller() {
  pkgdesc="File Roller integration for Aronnax (Compress..., Extract Here)"
  depends=(aronnax glib2 glibc file-roller)
  meson install -C build-nemo-fileroller --destdir="$pkgdir"
}
