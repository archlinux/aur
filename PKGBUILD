# Maintainer: Wyrd Company <support@wyrd.company>
pkgname='wyrd-deck-bin'
pkgver='0.1.4'
pkgrel=1
pkgdesc='Discord conversations for agents through a secret-holding service'
arch=('x86_64' 'aarch64')
url='https://github.com/wyrd-company/deck'
license=('Apache-2.0')
provides=('wyrd-deck')
conflicts=('wyrd-deck' 'deck')
options=('!strip')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://repo.wyrd.foo/artifacts/deck/0.1.4/deck_0.1.4_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://repo.wyrd.foo/artifacts/deck/0.1.4/deck_0.1.4_linux_aarch64.tar.gz")
sha256sums_x86_64=('6342d88f87c9cd8348210a977b3ad4912a833944c068ee15f8f41f0653fe072d')
sha256sums_aarch64=('bbfe2d8f9472e51c59614760bbfff879baf0970fed036ba6f3789c12faf28e7c')

package() {
  install -Dm755 "${srcdir}/deck" "${pkgdir}/usr/bin/deck"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/wyrd-deck/README.md"
}
