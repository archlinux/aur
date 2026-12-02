# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tit-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Developer toolbox TUI and CLI for encoding, hashing, JWT, regex, cron, UUIDs and more"
arch=('x86_64' 'aarch64')
url="https://github.com/Giladx/tit"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tit-v${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tit-v${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('735d66646cc8a8f4749f83c5f57c22eb63be5ebfa2ebbb12a4fcb6439df0d26a')
sha256sums_aarch64=('64bb7fd9e8f1bb7c3570f5e1818ba46df3db19c012f4420a49810db67ec18cf6')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tit-v${pkgver}-linux-x86_64" ;;
    aarch64) _dir="tit-v${pkgver}-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/tit" "${pkgdir}/usr/bin/tit"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
