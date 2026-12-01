# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ddns-watchdog-bin
pkgver=2.0.2
pkgrel=1
pkgdesc="Dynamic DNS client for DNSPod, AliDNS, Cloudflare and Huawei Cloud"
arch=('x86_64' 'aarch64')
url="https://github.com/y1jiong/ddns-watchdog"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/ddns-watchdog-client-${pkgver}-linux-amd64.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/ddns-watchdog-client-${pkgver}-linux-arm64.tar.xz")
sha256sums_x86_64=('a817e7fef8069a7220554873d620d6fd347aa51b9e1d326d1804d48ed7b83f9d')
sha256sums_aarch64=('442ae8f46a3574fe7d9dfc566aabf04398f2eddbc4cca1556d36e843f3ecdac4')

package() {
  install -Dm755 "ddns-watchdog-client" "${pkgdir}/usr/bin/ddns-watchdog-client"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
