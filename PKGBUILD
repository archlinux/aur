# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=karmada-bin
pkgver=1.20.0
pkgrel=1
pkgdesc="Open, Multi-Cloud, Multi-Cluster Kubernetes Orchestration"
arch=('x86_64' 'aarch64')
url="https://github.com/karmada-io/karmada"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/karmadactl-linux-amd64.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/karmadactl-linux-arm64.tgz")
sha256sums_x86_64=('743171e11c597117231fadb61befd249a7b86946fa20b31afcfe512e7cf58c94')
sha256sums_aarch64=('10e431811974b2036f475efc2f574d2a1aa3815b72a8c6bf9a879fc0f71c04aa')

package() {
  install -Dm755 "karmadactl" "${pkgdir}/usr/bin/karmadactl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
