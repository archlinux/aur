# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=parse-dmarc-bin
pkgver=1.8.0
pkgrel=1
pkgdesc="DMARC aggregate report parser with a built-in dashboard"
arch=('x86_64' 'aarch64')
url="https://github.com/dmarcguardhq/parse-dmarc"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/parse-dmarc_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/parse-dmarc_linux_arm64.tar.gz")
sha256sums_x86_64=('e0aa4ac1e26113570c24d03f42b6d585b13a41d8bf7e594a33b189ea1793a6e6')
sha256sums_aarch64=('5164f25c3345b5eee05dbafd34f2462cf88bf00f26574291d2e0dbc2d9416d6d')

package() {
  install -Dm755 "parse-dmarc" "${pkgdir}/usr/bin/parse-dmarc"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
