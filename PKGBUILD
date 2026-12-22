# Maintainer: Qingxu <me@linioi.com>

pkgname=yesplaymusic
pkgver=3.2.0
pkgrel=1
pkgdesc="Desktop music player with a plugin system"
arch=(
    'x86_64'
    'aarch64'
)
url="https://github.com/qier222/YesPlayMusic"
license=('GPL-3.0-or-later')
conflicts=(
    'yesplaymusic-bin'
    'yesplaymusic-electron'
    'yesplaymusic-git'
)
depends=(
    'gtk4'
    'hicolor-icon-theme'
    'mpv' # dlopened at runtime (libmpv.so.2)
)
optdepends=(
    'webkitgtk-6.0: plugin web sign-in'
    'xdg-utils: open URLs with default browser'
)
install="$pkgname.install"
options=('!strip' '!debug')
source_x86_64=(
    "YesPlayMusic-${pkgver}-linux-x64.tar.gz::https://github.com/qier222/YesPlayMusic/releases/download/v${pkgver}/YesPlayMusic-${pkgver}-linux-x64.tar.gz"
)
source_aarch64=(
    "YesPlayMusic-${pkgver}-linux-arm64.tar.gz::https://github.com/qier222/YesPlayMusic/releases/download/v${pkgver}/YesPlayMusic-${pkgver}-linux-arm64.tar.gz"
)
sha256sums_x86_64=('318dd4181c81b00c1b2ddf4be64cd51dbce4fe5ab9a879d9010f9437feedfede')
sha256sums_aarch64=('1f81f84f07654769295b691b8447b25fc09b0fa6c03b9ef16ab0c1e197b8b10f')

package() {
    local _arch
    case "$CARCH" in
    x86_64) _arch=x64 ;;
    aarch64) _arch=arm64 ;;
    esac

    local _src="$srcdir/YesPlayMusic-${pkgver}-linux-${_arch}"

    install -Dm755 "$_src/yesplaymusic" "$pkgdir/usr/bin/yesplaymusic"
    install -Dm644 "$_src/yesplaymusic.desktop" \
        "$pkgdir/usr/share/applications/yesplaymusic.desktop"
    install -Dm644 "$_src/yesplaymusic.png" \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/yesplaymusic.png"
}
