# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=gocsv-bin
pkgver=1.0.10
pkgrel=1
pkgdesc="Command-line CSV processing utility"
arch=('x86_64' 'aarch64')
url="https://github.com/aotimme/gocsv"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/aotimme/gocsv/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/gocsv-linux-amd64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/gocsv-linux-arm64.zip")
sha256sums=('a881934e68c810d9f959fd8ff069a3717372b0f914cf6130c84f83d6ef4420c5')
sha256sums_x86_64=('e73bf931ad5869e948123bd3d954b99be9f4c0cc09bb3cbe41ea3d55f69b824b')
sha256sums_aarch64=('91c5dac7314754ce9e072f8c880d80754ab635b3bcf9550ef7c84f6805cda7c3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="gocsv-linux-amd64" ;;
    aarch64) _dir="gocsv-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/gocsv" "${pkgdir}/usr/bin/gocsv"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
