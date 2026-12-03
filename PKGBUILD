# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=honeydet-bin
pkgver=1.8.0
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
sha256sums_x86_64=('650fb718555195fb85c0209968b520a8c312b8acfc28209b3b622d4dc20ed367')
sha256sums_aarch64=('fdbb467aa70958779e61d798f0b1a1de197a70a4a5ea250ae536dd1f86851ec9')

package() {
  install -Dm755 "honeydet" "${pkgdir}/usr/bin/honeydet"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
