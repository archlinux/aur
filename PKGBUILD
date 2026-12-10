# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=b9s-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="Keyboard-driven terminal UI for Beads issues, modelled on k9s"
arch=('x86_64' 'aarch64')
url="https://github.com/vanderheijden86/b9s"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/b9s_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/b9s_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('f63086067fef68d36ec49d58677c358561ea3dbb5b9a398ad348920c2ae01da4')
sha256sums_aarch64=('7c62b7e6f60814bb0dc0e1cdfe40045464f7b6ecf70fcf56aaed08f534a73023')

package() {
  install -Dm755 "b9s" "${pkgdir}/usr/bin/b9s"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
