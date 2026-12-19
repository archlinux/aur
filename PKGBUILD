# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=aspect-cli-bin
pkgver=2026.51.20
pkgrel=1
pkgdesc="Correct, fast and usable Bazel wrapper CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/aspect-build/aspect-cli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/aspect-${pkgver}.x86_64_linux.bottle.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/aspect-${pkgver}.arm64_linux.bottle.tar.gz")
sha256sums_x86_64=('e1b23a6f30b2cc00f1dfe799fb372e67e3c0f10d259a96c4221e0311208d65e0')
sha256sums_aarch64=('d1b90562a8e5469daa351aa5dedf6aca7812d9b89644a37057fa99fef66c824d')

package() {
  install -Dm755 "aspect/${pkgver}/bin/aspect" "${pkgdir}/usr/bin/aspect"
  install -Dm644 "aspect/${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "aspect/${pkgver}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
