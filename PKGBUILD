# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=uptrace-bin
pkgver=2.2.0
pkgrel=1
pkgdesc="Open source APM: OpenTelemetry traces, metrics, and logs"
arch=('x86_64' 'aarch64')
url="https://github.com/uptrace/uptrace"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/uptrace/uptrace/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/uptrace_linux_amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/uptrace_linux_arm64")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('82fa50e41b188063093b3df458629ec2eb1a94c7ff6741ac72b42288de7ca338')
sha256sums_aarch64=('907c1c23c67ab60afb2fab92c2cb0a03e3db5450a4e59db2759781fff97aa938')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/uptrace"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
