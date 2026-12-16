# Maintainer: M-Maciej <io3v819oa@mozmail.com>

pkgname=hyprland-screenshot
pkgver=1.1.1
pkgrel=1
pkgdesc="A Hyprland screenshot tool with frozen-screen area selection, window, cursor-monitor, and all-monitors modes using grim, slurp, wayfreeze, wl-copy, libnotify, and libcanberra."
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
sha256sums=('1f49aca40c7805e3acb4de94aaf3872d4b085ec9debeab53a0046bdf9f9ff853'
            '6baec815498f2fba64e76ad1b87ba1391971257c62ed8e4251b812fd50db0f3b')

package() {
  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
