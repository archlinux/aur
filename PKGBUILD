# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=canary-checker-bin
_pkgname=canary-checker
pkgver=1.2.0
pkgrel=1
pkgdesc="Kubernetes-native health check platform"
arch=('x86_64' 'aarch64')
url="https://github.com/flanksource/canary-checker"
license=('Apache-2.0')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/flanksource/canary-checker/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64::${_dl}/canary-checker_linux_amd64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${_dl}/canary-checker_linux_arm64")
sha256sums=('b40930bbcf80744c86c46a12bc9da056641d722716c378f5659b9e555ef833e1')
sha256sums_x86_64=('96548c6a252165dede41e17223bb01648641ff8e4c8870ad72d1233623bf5d16')
sha256sums_aarch64=('4b91a0cfe43dec23319ce52f4ee7a51ae69c2b4a3c6dfe691d6b169398ee61aa')

package() {
  install -Dm755 "${_pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/canary-checker"
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
