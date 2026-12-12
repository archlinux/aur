# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=honeydet-bin
pkgver=1.9.0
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
sha256sums_x86_64=('9b760c45e207538d9c4b962cc5cf3ab04f2260e688cc6d8ffa2291526e8fb2f8')
sha256sums_aarch64=('6931855dbdf673fa2989fbec97e1b0487e27f2751f825437086f85b88b3e5512')

package() {
  install -Dm755 "honeydet" "${pkgdir}/usr/bin/honeydet"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
