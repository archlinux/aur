# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rigtop-bin
pkgver=0.40.0
pkgrel=1
pkgdesc="System monitor for workstations, laptops and NAS with storage health, per-process GPU memory"
arch=('x86_64' 'aarch64')
url="https://github.com/akivajp/rigtop"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rigtop-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rigtop-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a6730d5c594134c76eea52d5d13d34c35d5aa0d6928bb488a37b09af1a2f607f')
sha256sums_aarch64=('6050d102735843556dad6b60055893226b688ea6621e6f342d5014c26194a42a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rigtop-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="rigtop-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  cd "$_dir"
  install -Dm755 "rigtop" "${pkgdir}/usr/bin/rigtop"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.ja.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
