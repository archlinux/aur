# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=git-koi-bin
pkgver=1.1.1
pkgrel=1
pkgdesc="Draw a pixel-art koi GIF from a GitHub account's public activity"
arch=('x86_64' 'aarch64')
url="https://github.com/yalongwastaken/git-koi"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/git-koi-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/git-koi-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('4c1d1d2622ac80ac4d84cafce57ad3aa624ae215d062eeb1b161896b69f6408f')
sha256sums_aarch64=('1e589e43be6744d8657afcc5f3c925b530af99fa981e4ac42549e21e65de0763')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="git-koi-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="git-koi-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/git-koi" "${pkgdir}/usr/bin/git-koi"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
