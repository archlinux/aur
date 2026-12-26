# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hyscribe-bin
pkgver=0.2.10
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
sha256sums_x86_64=('d91de4ab3062ab9e048bc7626844be5362bcfa0e036e362c423001e2ad7543b8')
sha256sums_aarch64=('074ff14f2a38fc655e9d35538727a611380569e44cd265d66f285edc63dab6fb')

package() {
  install -Dm755 "hyscribe/hyscribe" "${pkgdir}/usr/bin/hyscribe"
  install -Dm644 "hyscribe/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "hyscribe/docs/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
