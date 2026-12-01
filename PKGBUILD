# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=safe-anything-bin
pkgver=1.2.0
pkgrel=1
pkgdesc="Security scanner for code vulnerabilities, secrets, configs and dependencies"
arch=('x86_64' 'aarch64')
url="https://github.com/erkamyaman/safe-anything"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/safe-anything-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/safe-anything-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('12b571cc5f1e2ce8f77f69ff725d9bcc3f178a58f9352350bbe6c7292254c9e5')
sha256sums_aarch64=('d1ac663675d8bcbefe7ad30d6f72190c02ca18c2581e8a7a5c3a342d27531d6b')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="safe-anything-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="safe-anything-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/safe-anything" "${pkgdir}/usr/bin/safe-anything"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
