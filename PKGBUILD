# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flowctl-bin
pkgver=0.16.1
pkgrel=1
pkgdesc="Self-service workflow execution platform"
arch=('x86_64' 'aarch64')
url="https://github.com/cvhariharan/flowctl"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/flowctl_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/flowctl_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('ce0f7cd331cff671e0b14285fe0e5edfffdc470a07356c63afc5f2aeff5f7fe3')
sha256sums_aarch64=('97b5042208bec74ecf1814f6203c177d2a1cd7259eb13562ac4c204658711c83')

package() {
  install -Dm755 "flowctl" "${pkgdir}/usr/bin/flowctl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
