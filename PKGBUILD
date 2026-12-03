# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=safebucket-bin
pkgver=0.9.1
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
sha256sums_x86_64=('d0e8e9a9962a4c58ac91b517efdd1870828f7c9f34325746ae96fa3ca2246dff')
sha256sums_aarch64=('ac375ce1fa30a367f00da75b0ff978fe4491058f0439eb10b0db914376454f20')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/safebucket"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
