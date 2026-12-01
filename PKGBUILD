# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mirrorproxy-bin
pkgver=1.8.2
pkgrel=1
pkgdesc="Mirror and download accelerator for GitHub, Docker, npm, PyPI, Cargo and more"
arch=('x86_64' 'aarch64')
url="https://github.com/inbjo/MirrorProxy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/inbjo/MirrorProxy/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mirrorproxy-client-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mirrorproxy-client-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('d12faa744c2f445332aa3c981453269c10157d920bc433abfc9945f55b1454d8')
sha256sums_x86_64=('fed48d3f09a51ece5da72e2beecda558a802712d346d65a85bb84f2caae56bf6')
sha256sums_aarch64=('ee14dd45371b03529d1e279c6dd325363a856d07916db68c304034f8073e5f74')

package() {
  install -Dm755 "mirrorproxy" "${pkgdir}/usr/bin/mirrorproxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
