# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=hyscribe-bin
pkgver=0.2.6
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
sha256sums_x86_64=('5d35f5ebf5209f81f3a9464502ac0c59c908ad3ab6cc321079ea75e0179fb03b')
sha256sums_aarch64=('7c136c5339f2ae2311f7af78b27e40354a8d49dc0c4d2930632297257d7d0304')

package() {
  install -Dm755 "hyscribe/hyscribe" "${pkgdir}/usr/bin/hyscribe"
  install -Dm644 "hyscribe/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "hyscribe/docs/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
