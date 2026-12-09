# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dfdisk-bin
pkgver=0.2.4
pkgrel=1
pkgdesc="Modern forensic disk imaging, damaged media rescue and evidence management"
arch=('x86_64' 'aarch64')
url="https://github.com/tylerstyle/dfdisk"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dfdisk-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dfdisk-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4c85b420b811b84db91ed1ef3ab968eeca8d90cae779ba0a699c6244200cd5ab')
sha256sums_aarch64=('d176e0be75e744d6e44a883eddeb28c9afb75bbb75cc905c2f4cf5b8de31ef75')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="dfdisk-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="dfdisk-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  cd "$_dir"
  install -Dm755 "dfdisk" "${pkgdir}/usr/bin/dfdisk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
