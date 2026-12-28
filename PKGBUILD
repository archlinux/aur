# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=daptin-bin
pkgver=0.13.86
pkgrel=1
pkgdesc="Self-hosted application server for schema-driven APIs, identity, files, automation, integrations, realtime, metering, and protocols"
arch=('x86_64' 'aarch64')
url="https://github.com/daptin/daptin"
license=('LGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/daptin-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/daptin-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('648072eaea984c9a47d218e7bed05679f0f456e242443ddc66bf1a460b96b6bc')
sha256sums_aarch64=('730873279b5e06e1e4c18a2f871af681ebc0dc191bea12aee08be2657329f0aa')

package() {
  install -Dm755 "./daptin" "${pkgdir}/usr/bin/daptin"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
