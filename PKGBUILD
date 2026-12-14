# Maintainer: xii69 <xii69@yahoo.com>

pkgname=phoenix-launcher
_pkgver=1.6.0-beta.16
# 1.6.0beta.15 is older than 1.6.0 for pacman. Up to 1.6.0_beta.14 it was the other way around, which
# the epoch makes up for
pkgver=${_pkgver/-/}
pkgrel=1
epoch=1
pkgdesc="Fast and modern Minecraft Launcher"
arch=('x86_64')
url="https://phoenixclient.ir"
license=('LicenseRef-PhoenixLauncher')
depends=(
    'gtk3'
    'hicolor-icon-theme'
    'libayatana-appindicator'
    'webkit2gtk-4.1'
    'xdg-utils'
    'xorg-xrandr'
)
options=('!strip' '!debug')
source=(
    "https://phoenix.enderchest.ir/lnchr/Phoenix-Launcher_${_pkgver}_amd64.deb"
    "LICENSE"
)
sha256sums=(
    '24d92222eca987130f65c88ba09b816eff394c5743d028ea9ead66dce60f20d7'
    '97cede7d05329d19af7f0151f4d54b9b18e85c0c771fb63fb4993eda1f56247a'
)

package() {
    bsdtar -xf data.tar.* -C "$pkgdir"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Makes the launcher show how to update with an AUR helper instead of updating itself:
    # src-tauri/src/commands/updater.rs
    install -Dm644 /dev/null "$pkgdir/usr/share/phoenix-launcher/package-managed"
}
