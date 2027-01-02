# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-httpbin-bin
pkgver=2.27.2
pkgrel=1
pkgdesc="Go port of httpbin, the HTTP request and response testing service"
arch=('x86_64' 'aarch64')
url="https://github.com/mccutchen/go-httpbin"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/go-httpbin-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/go-httpbin-linux-arm64.tar.gz")
sha256sums_x86_64=('d2d6119d1f61f72cb70c8ca3b04a48394f8818c1f58e10e9570ea2bc6bc00bc9')
sha256sums_aarch64=('1d4d20532171e5c52284e77ccb63c7970ff9948f7b9c52ca73340a2e45ddf441')

package() {
  install -Dm755 "go-httpbin" "${pkgdir}/usr/bin/go-httpbin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
