# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=herdr-nvim-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="Neovim integration for the herdr workspace"
arch=('x86_64' 'aarch64')
url="https://github.com/ChmaraX/herdr-nvim"
license=('MIT')
depends=('glibc' 'libgcc' 'zlib')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ChmaraX/herdr-nvim/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/herdr-nvim-app-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/herdr-nvim-app-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('536eeb3e3c1f269843db27bebd93b86fa8e3cd18c22616854ea0f31445734042')
sha256sums_x86_64=('d628125b72f8311485ba4165706df4e404f3119319b09163d488a090a9c8b839')
sha256sums_aarch64=('b978bfa76095c17014e5c4a80cf00b4ee3b4ba0f704ca5c9d25394daa6b3e31f')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="herdr-nvim-app-x86_64-unknown-linux-gnu/bin" ;;
    aarch64) _dir="herdr-nvim-app-aarch64-unknown-linux-gnu/bin" ;;
  esac
  install -Dm755 "${_dir}/herdr-nvim" "${pkgdir}/usr/bin/herdr-nvim"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
