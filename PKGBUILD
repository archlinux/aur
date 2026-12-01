# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=honeydet-bin
pkgver=1.7.0
pkgrel=1
pkgdesc="Signature-based honeypot detector"
arch=('x86_64' 'aarch64')
url="https://github.com/referefref/honeydet"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/honeydet_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/honeydet_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('76f97cc4e18947ac02fe101f94d4e7bbe6961d29e98d5246ee227b23e23f95b8')
sha256sums_aarch64=('bb4bc0e07b0deb43706cd0f8272f7818bff9b4d5b4c85b5f567c93dc766391c6')

package() {
  install -Dm755 "honeydet" "${pkgdir}/usr/bin/honeydet"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
