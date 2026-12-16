# Maintainer: M-Maciej <io3v819oa@mozmail.com>

pkgname=hyprland-screenshot
pkgver=1.2.1
pkgrel=1
pkgdesc="Hyprland screenshot tool with built-in zero-freeze compositor plugin (hyprselect), wayfreeze fallback, cursor-monitor, window, and all-monitors modes."
arch=('x86_64' 'aarch64')
url="https://github.com/M-Maciej/hyprland-screenshot"
license=('MIT')
depends=(
  'bash'
  'grim'
  'slurp'
  'wayfreeze'
  'wl-clipboard'
  'hyprland'
  'jq'
  'libnotify'
  'libcanberra'
  'xdg-utils'
)
makedepends=(
  'gcc'
  'make'
  'pkgconf'
)
optdepends=(
  'noto-fonts-emoji: display emoji icons in notifications'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('8bb334b7fcca750fdf1cb44023e0104a6afdf0edd4726c564932f7552238db1d')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make -C plugin all
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 "${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm755 "plugin/hyprselect.so" "${pkgdir}/usr/lib/${pkgname}/hyprselect.so"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
