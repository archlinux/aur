# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tmpmail-cli-bin
pkgver=0.3.9
pkgrel=1
pkgdesc="Disposable email addresses from the terminal, with verification code extraction"
arch=('x86_64' 'aarch64')
url="https://github.com/qorvyx/tmpmail"
license=('GPL-3.0-or-later')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'tmpmail' 'tmpmail-git')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tmpmail-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tmpmail-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('531600ec4415bc357eb3b9e08d7d4c427f6943680853d668010d1f9c54275a46')
sha256sums_aarch64=('b1f68df4cd406184f324ee4ead7fd3cb06ea6a6f8bec10323d0b2cfe85a08ac5')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tmpmail-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="tmpmail-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/tmpmail" "${pkgdir}/usr/bin/tmpmail"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
