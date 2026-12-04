# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reostream-bin
pkgver=0.2.19
pkgrel=1
pkgdesc="Reolink camera proxy serving RTSP and HTTP for NVRs"
arch=('x86_64' 'aarch64')
url="https://github.com/VoltTech21/reostream"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/VoltTech21/reostream/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/reostream-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/reostream-linux-arm64")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('18ca74043c5ca74ba041bc5f1f7ee47653b58792d98eb864ee2bc0b825248007')
sha256sums_aarch64=('860365b0c5791caf2141f4a3de92cd91b2aa9a336b2029bf6b019cdd91a801bd')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/reostream"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
