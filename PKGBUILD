# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mvdsv-bin
pkgver=1.11
pkgrel=1
pkgdesc="MVDSV: a QuakeWorld server"
arch=('x86_64' 'aarch64')
url="https://github.com/qw-group/mvdsv"
license=('GPL-2.0-only')
depends=('curl' 'glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/qw-group/mvdsv/${pkgver}/LICENSE.md")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/mvdsv_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/mvdsv_linux_arm64")
sha256sums=('310782e1abd43c4de6217c513e328bddf999d39302d67c6e05b10a59959827af')
sha256sums_x86_64=('6227295a2e636182e819e63fbd61231252157cda6206eb19e1376bd3e6d10f16')
sha256sums_aarch64=('d76923ed35851dc4cd5318ac3242296ee53810272510869e856eab1d46da90fa')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/mvdsv"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
