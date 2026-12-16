# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-view-bin
pkgver=0.46.5
pkgrel=1
pkgdesc="Monitor many Claude Code sessions at once"
arch=('x86_64' 'aarch64')
url="https://github.com/tombelieber/claude-view"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/tombelieber/claude-view/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/claude-view-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/claude-view-linux-arm64.tar.gz")
sha256sums=('84bb8429236392333e09419d32ed6c5ce537d9039818c7a9cc85ffc30f6a232c')
sha256sums_x86_64=('e1b85a7fd78143742aeab87f6c309a7a2e9926b0ed01c24f1869dcd283240bcc')
sha256sums_aarch64=('a9255082f0dfa89398bb03221a7346bbfaa90e4982d9e39783d107c66dfebf2e')

package() {
  install -Dm755 "./claude-view" "${pkgdir}/usr/bin/claude-view"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
