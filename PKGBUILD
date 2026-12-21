# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rustinel-bin
pkgver=1.13.0
pkgrel=1
pkgdesc="Endpoint detection with Sigma, YARA and IOC rules on native telemetry"
arch=('x86_64' 'aarch64')
url="https://github.com/Karib0u/rustinel"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Karib0u/rustinel/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rustinel-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rustinel-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums=('58d1e17ffe5109a7ae296caafcadfdbe6a7d176f0bc4ab01e12a689b0499d8bd')
sha256sums_x86_64=('2e73157b02de395fe3e54b9a3442bcd323892a0b8f8981a332f0827fdc1ede9c')
sha256sums_aarch64=('f3431ba90a534e7676966b46f6eb7dc5d7976188ae2a30bb95f4edc3a4bf1d76')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rustinel-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="rustinel-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/rustinel" "${pkgdir}/usr/bin/rustinel"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
