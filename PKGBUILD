# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=libredesk-bin
pkgver=2.10.0
pkgrel=1
pkgdesc="Open-source, self-hosted customer support desk in a single binary"
arch=('x86_64' 'aarch64')
url="https://github.com/abhinavxd/libredesk"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/libredesk_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/libredesk_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('aa4a4416ac55d780b44d72c3a845a508cea79fa3c4a3b67ffbc663a30b4f4e2a')
sha256sums_aarch64=('f0baa4065d569b500191a34090caaf65224a4255d5820c8ddfce77b5f3efd48a')

package() {
  install -Dm755 "libredesk" "${pkgdir}/usr/bin/libredesk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
