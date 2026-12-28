# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flowlens-bin
pkgver=0.7.4
pkgrel=1
pkgdesc="A cross-platform network traffic analyzer with process, IP, and outbound-domain attribution"
arch=('x86_64' 'aarch64')
url="https://github.com/power4j/flowlens"
license=('GPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/flowlens-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/flowlens-v${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('1e78f956e7f0ad5890086f21e18ff502680273ef75dd069778ad97631bd763b7')
sha256sums_aarch64=('e3897d1e82bcc516e0f00b5ab47a5243b72f9b85596a851ffa8a02ce4ae72a59')

package() {
  install -Dm755 "flowlens" "${pkgdir}/usr/bin/flowlens"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
