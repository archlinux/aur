# Maintainer: M-Maciej <io3v819oa@mozmail.com>

pkgname=hyprland-screenshot
pkgver=1.2.0
pkgrel=1
pkgdesc="A Hyprland screenshot tool with zero-freeze compositor-native area selection (hyprselect plugin), wayfreeze fallback, cursor-monitor, window, and all-monitors modes."
arch=('any')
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
optdepends=(
  'noto-fonts-emoji: display emoji icons in notifications'
)
source=("${pkgname}.sh" "LICENSE")
sha256sums=('4d213aa90d59f44f75022c9d8b0662c843976159e4042b252eccf5040f4bafe8'
            '6baec815498f2fba64e76ad1b87ba1391971257c62ed8e4251b812fd50db0f3b')

package() {
  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
