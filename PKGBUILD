# Maintainer: imjiaoyuan <imjiaoyuan@gmail.com>

pkgname=autocycler-bin
_pkgname=autocycler
pkgver=0.8.2
pkgrel=1
pkgdesc="Tool for combining multiple long-read assemblies into a consensus"
arch=('x86_64')
url="https://github.com/rrwick/Autocycler"
license=('GPL-3.0-only')
provides=("autocycler=$pkgver")
conflicts=('autocycler')
options=('!strip' '!debug')
source=(
  "https://github.com/rrwick/Autocycler/releases/download/v${pkgver}/autocycler-linux-x86_64-musl-v${pkgver}.tar.gz"
  "https://raw.githubusercontent.com/rrwick/Autocycler/v${pkgver}/LICENSE"
)
sha256sums=('49be88f72456207df5180cdfcc8466988e9dff5bd4729b6d8fd2fa1c5cbff6c3'
            '8ceb4b9ee5adedde47b31e975c1d90c73ad27b6b165a1dcd80c7c545eb65b903')

package() {
  install -Dm755 "${srcdir}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
