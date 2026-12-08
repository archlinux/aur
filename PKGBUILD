# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dnvm-bin
pkgver=1.1.5
pkgrel=1
pkgdesc="Install and update .NET SDKs"
arch=('x86_64' 'aarch64')
url="https://github.com/dn-vm/dnvm"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/dn-vm/dnvm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dnvm-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dnvm-${pkgver}-linux-arm64.tar.gz")
sha256sums=('3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('e974cf4ce428abaefc4052a8cdb8febc8a467dfb16a7c749fd705e681c0f6da4')
sha256sums_aarch64=('871c3b6727aa292f4a00a2f64d79830228a0c0a8d0626aeac070f7e7f9bdd19f')

package() {
  install -Dm755 "dnvm" "${pkgdir}/usr/bin/dnvm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
