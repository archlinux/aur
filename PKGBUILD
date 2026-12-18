# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hyscribe-bin
pkgver=0.2.7
pkgrel=1
pkgdesc="Self-hosted CMS written in Rust, a drop-in replacement for WordPress"
arch=('x86_64' 'aarch64')
url="https://github.com/hyscaler/hyscribe"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/hyscribe_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/hyscribe_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('7231ebf40f853b2bea62fc369a6f24b2e5c3fe65a398d2a94b44b49b1284b481')
sha256sums_aarch64=('c82b613671dd7f0e53ccb40127be4a60a086f0fb1ef05b7032b741eaae479187')

package() {
  install -Dm755 "hyscribe/hyscribe" "${pkgdir}/usr/bin/hyscribe"
  install -Dm644 "hyscribe/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "hyscribe/docs/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
