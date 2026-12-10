# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ssosync-bin
pkgver=2.12.3
pkgrel=1
pkgdesc="Sync Google Workspace users and groups into AWS SSO"
arch=('x86_64' 'aarch64')
url="https://github.com/awslabs/ssosync"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ssosync_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ssosync_Linux_arm64.tar.gz")
sha256sums_x86_64=('5a978fbd67f862b3490711f0d2ed9bc89aa1b238b2bc4e5bb076041b502543c1')
sha256sums_aarch64=('f843e8c5693def35a72b4b74551649f6b68da783f31115907a64e73a74965378')

package() {
  install -Dm755 "ssosync" "${pkgdir}/usr/bin/ssosync"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
