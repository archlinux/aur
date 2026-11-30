# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=localix-cli-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="Agent runtime for coding and CI"
arch=('x86_64' 'aarch64')
url="https://github.com/localixai/localix-cli"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/localix-cli-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/localix-cli-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3059938abea057bc0bb8f0a57ad987cd11ad865f4315790de20ea65907795000')
sha256sums_aarch64=('556d25ae6d72a5d276c15267cbedb049bb80563229265c2a22485c8f08e28814')

package() {
  install -Dm755 "llx" "${pkgdir}/usr/bin/llx"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
