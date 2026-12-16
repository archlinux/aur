# Maintainer: M-Maciej <io3v819oa@mozmail.com>

pkgname=hyprland-screenshot
pkgver=1.1.0
pkgrel=1
pkgdesc="A Hyprland screenshot tool with frozen-screen area selection, window, cursor-monitor, and all-monitors modes using grim, slurp, wayfreeze, wl-copy, libnotify, and libcanberra."
arch=('any')
url="https://github.com/M-Maciej/hyprland-screenshot"
license=('MIT')
depends=(
  'bash'
  'grim'
  'slurp'
  'wl-clipboard'
  'hyprland'
  'jq'
  'libnotify'
  'libcanberra'
  'xdg-utils'
)
optdepends=(
  'wayfreeze-git: visually freeze all monitors before slurp so website dropdowns/popups stay visible while selecting'
  'imagemagick: fallback pre-capture crop when wayfreeze is not installed'
  'ffmpeg: alternative fallback pre-capture crop when wayfreeze and imagemagick are not installed'
  'noto-fonts-emoji: display emoji icons in notifications'
)
source=("${pkgname}.sh" "LICENSE")
sha256sums=('0dfef0a0ca0e9e106d39db151fac71b1a9d8f1a5f9a6823d484d568e5c0a7d76'
            '6baec815498f2fba64e76ad1b87ba1391971257c62ed8e4251b812fd50db0f3b')

package() {
  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
