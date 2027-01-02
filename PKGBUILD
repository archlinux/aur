# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=luksbox-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="Store sensitive files in encrypted containers on the cloud or shared media"
arch=('x86_64' 'aarch64')
url="https://github.com/PentHertz/LUKSbox"
license=('Apache-2.0')
depends=('glibc' 'libfido2' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/luksbox-x86_64-linux-jammy.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/luksbox-aarch64-linux-jammy.tar.gz")
sha256sums_x86_64=('d3a8de8126cdcd57666acbef31c74ebe13b2053105d0449c3caa54ca8b9e6268')
sha256sums_aarch64=('7d79bde49bc48ecd1b5429814d269e6aca9b3b9f536ca856ed67afaefb12be3a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="." ;;
    aarch64) _dir="." ;;
  esac
  install -Dm755 "${_dir}/luksbox-gui" "${pkgdir}/usr/bin/luksbox-gui"
  install -Dm755 "${_dir}/luksbox" "${pkgdir}/usr/bin/luksbox"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
