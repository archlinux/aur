# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gonc-bin
pkgver=2.6.21
pkgrel=1
pkgdesc="Netcat with automated NAT traversal, secure P2P, file transfer and proxying"
arch=('x86_64' 'aarch64')
url="https://github.com/threatexpert/gonc"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/threatexpert/gonc/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/gonc_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/gonc_linux_arm64")
sha256sums=('83c3d1731419402c8aebb8ffd26ce9e7f6bccb5faedd86c9bbe2336bc203f775')
sha256sums_x86_64=('9572d774b398b0dc5ffff57fe48aa19d302884699aa98ca06e4d39b6841b19d4')
sha256sums_aarch64=('4b13f231155d09ec4f654d640f3dbe8dfbc5d676fd0c79aa07101ac214b8da8a')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/gonc"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
