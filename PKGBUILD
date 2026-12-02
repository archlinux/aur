# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tmpmail-cli-bin
pkgver=0.3.7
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
sha256sums_x86_64=('d3dcde25b874bb8358a8b72f7aa020bc7150df8473a85bdab95cd4f8f2a7ca16')
sha256sums_aarch64=('b90ab084b2f56fc1ac2273c1dc46c427f5be5868ff61d1c875bd473ac5a5d1ed')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tmpmail-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="tmpmail-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/tmpmail" "${pkgdir}/usr/bin/tmpmail"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
