# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hyscribe-bin
pkgver=0.2.4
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
sha256sums_x86_64=('c7bbf2713acdbbf7cfb5e0250030ee535e7ed8b123395add5b6754adc7c93fcc')
sha256sums_aarch64=('9af3810875f65d7ee50678d2469a257db14bb7103fbf4ff0f5961ead7a0ad99e')

package() {
  install -Dm755 "hyscribe/hyscribe" "${pkgdir}/usr/bin/hyscribe"
  install -Dm644 "hyscribe/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "hyscribe/docs/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
