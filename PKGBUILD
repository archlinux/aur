# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hyscribe-bin
pkgver=0.2.3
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
sha256sums_x86_64=('d0aac16fc053449c0c1e8d5af40dc368b80db9392dc70f454a82e49c5b73f9fd')
sha256sums_aarch64=('f2325c0b6c26955d80627f9f548419c39eb32ff5611f7135def07439fd401e53')

package() {
  install -Dm755 "hyscribe/hyscribe" "${pkgdir}/usr/bin/hyscribe"
  install -Dm644 "hyscribe/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "hyscribe/docs/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
