# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=certs-maker-bin
pkgver=3.8.4
pkgrel=1
pkgdesc="Generate self-signed TLS certificates or a local CA with signed certificates"
arch=('x86_64' 'aarch64')
url="https://github.com/soulteary/certs-maker"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/certs-maker_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/certs-maker_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('4970218e7124f133eb4d388bca241e4c509dbb7af62e759fb86d1ccbbf87a584')
sha256sums_aarch64=('bd4803869cb1277fe95a640291c70d6975e1af5259b84bee0fc6d80ff3f307ca')

package() {
  install -Dm755 "certs-maker" "${pkgdir}/usr/bin/certs-maker"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
