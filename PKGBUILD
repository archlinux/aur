pkgname='peaproxy-bin'
pkgver=3.4.1
pkgrel=1
pkgdesc='Localhost multi-provider AI gateway with API keys, local runtimes, and optional subscription OAuth'
url='https://github.com/ks1686/peaproxy'
arch=('aarch64' 'x86_64')
license=('MIT')
provides=('peaproxy')
conflicts=('peaproxy')

source_aarch64=("${pkgname}_${pkgver}_aarch64.tar.gz::https://github.com/ks1686/peaproxy/releases/download/v${pkgver}/peaproxy_${pkgver}_linux_arm64.tar.gz")
sha256sums_aarch64=('f9d01aca187b40e8cc0646a4fac5d8a25528cf713d9c039f4b5e822e9555120f')

source_x86_64=("${pkgname}_${pkgver}_x86_64.tar.gz::https://github.com/ks1686/peaproxy/releases/download/v${pkgver}/peaproxy_${pkgver}_linux_amd64.tar.gz")
sha256sums_x86_64=('5bd133f98a8a4f623276bf8291692f8ffa003c49dbd09e59cf16f1f5100b3263')

package() {
  install -Dm755 "./peaproxy" "${pkgdir}/usr/bin/peaproxy"
}
