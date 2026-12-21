# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=backupx-bin
pkgver=3.0.0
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
sha256sums_x86_64=('1e34c8aa5813e8ba1c6693cecc15c58635d85f64cc59745a361aeeb3861da84a')
sha256sums_aarch64=('da1f530074bcfe7640f0ad092a53b54c4b5bb7125625fe017872e197fbbe2b20')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="backupx-v${pkgver}-linux-amd64" ;;
    aarch64) _dir="backupx-v${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/backupx" "${pkgdir}/usr/bin/backupx"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
