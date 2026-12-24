# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=codex-manager-bin
pkgver=0.8.0
pkgrel=1
pkgdesc="Codex cli Codex cli"
arch=('x86_64' 'aarch64')
url="https://github.com/qxcnm/Codex-Manager"
license=('MIT')
depends=('glibc' 'libgcc' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/qxcnm/Codex-Manager/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.zip::${_dl}/CodexManager-web-linux-x86_64.zip")
source_aarch64=("${pkgname}-${pkgver}-aarch64.zip::${_dl}/CodexManager-web-linux-arm64.zip")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('6194050df5ec8e506ea91f2ea70eeef7e63adb7794e56af56ed99a6a04f5fe2c')
sha256sums_aarch64=('ffdbe339e0e635c18a634b5d59b3bced936e41311385ff557588c91d25636301')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="CodexManager-service-linux-x86_64" ;;
    aarch64) _dir="CodexManager-service-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/codexmanager-start" "${pkgdir}/usr/bin/codexmanager-start"
  install -Dm755 "${_dir}/codexmanager-service" "${pkgdir}/usr/bin/codexmanager-service"
  install -Dm755 "${_dir}/codexmanager-web" "${pkgdir}/usr/bin/codexmanager-web"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
