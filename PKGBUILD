# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=digcrawl-bin
pkgver=1.0.7
pkgrel=1
pkgdesc="Local-first content crawler for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/originaleric/digcrawl"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/digcrawl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/digcrawl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b2b4c758462f4d841dff45bc7bd3ab395be571854f09f1907634d42a7011adad')
sha256sums_aarch64=('073adf2d0802f2921140c10b3af9e76a38d2e11bda1f10fca8acd10844269401')

package() {
  install -Dm755 "digcrawl" "${pkgdir}/usr/bin/digcrawl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
