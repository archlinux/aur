# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=backupx-bin
pkgver=3.2.0
pkgrel=1
pkgdesc="Self-hosted backup management platform for servers"
arch=('x86_64' 'aarch64')
url="https://github.com/Awuqing/BackupX"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/Awuqing/BackupX/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/backupx-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/backupx-linux-arm64.tar.gz")
sha256sums=('20db17609bd84fa6fd3007c981b20cd6cebc92efcd3a921525c73aaef9062c96')
sha256sums_x86_64=('54be0bbd52b85d11f9e31a21c225659d28ec80d0b871876300e36143f312430b')
sha256sums_aarch64=('37e69cd54f9dc2ebcd862e1b51ab25a75fb9de72c6915e0871dc3ff0c970058a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="backupx-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="backupx-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/backupx" "${pkgdir}/usr/bin/backupx"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
