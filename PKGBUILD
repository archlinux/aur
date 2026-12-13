# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=vibeguard-bin
pkgver=0.2.7
pkgrel=1
pkgdesc="Lightweight privacy guard for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/inkdust2021/VibeGuard"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/inkdust2021/VibeGuard/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/vibeguard_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/vibeguard_linux_arm64.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('06ef23cdf84ef1601ebc712e07a1e838655a2019f58fe19f851ad2181ee8941d')
sha256sums_aarch64=('12af0fa007f55c7068b9aa39c910298e673f7340e6cb40fc4acf2cfc2fd27618')

package() {
  install -Dm755 "vibeguard" "${pkgdir}/usr/bin/vibeguard"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
