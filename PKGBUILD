# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dumbproxy-bin
pkgver=1.52.6
pkgrel=1
pkgdesc="Simple, scriptable, secure HTTP and SOCKS5 forward proxy"
arch=('x86_64' 'aarch64')
url="https://github.com/SenseUnit/dumbproxy"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/SenseUnit/dumbproxy/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/dumbproxy.linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/dumbproxy.linux-arm64")
sha256sums=('c038c0837a6bd409247675e6bca6bbe153c8c7103c077dc25d317c4b7717f807')
sha256sums_x86_64=('fc60c420a0bd69a242e7c0794de6b7a3a7ff4be3a1cb1ef0b5355a7a45e49cdf')
sha256sums_aarch64=('52cf32951e6f8a7025eab4dbaabf00de5bd199b10678bd526240d56e7a25338f')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/dumbproxy"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
