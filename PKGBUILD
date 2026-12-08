# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=safebucket-bin
pkgver=0.9.3
pkgrel=1
pkgdesc="Self-hosted file sharing service"
arch=('x86_64' 'aarch64')
url="https://github.com/safebucket/safebucket"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/safebucket/safebucket/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/safebucket-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/safebucket-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('2481b2bb391452f080f5dd5f5672c2613cbf7715421bdf387af31dd0a3d44568')
sha256sums_aarch64=('6851339fa78e8b8f36ae94a5e09b5c5fd6eeabc6b07d8080fe6f391d6247f489')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/safebucket"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
