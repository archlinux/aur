# Maintainer: canersin <139127503+canersin@users.noreply.github.com>
pkgname=unhush-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='Opens sites blocked by DPI with one button; finds the zapret2 method that works (ready-made binary)'
arch=(x86_64 aarch64)
url='https://github.com/canersin/unhush'
license=(GPL-3.0-only)
depends=(
    glibc
    hicolor-icon-theme
    libgcc
    nftables
    zapret2 # engine and its Lua files, from /opt/zapret2
    # the desktop app loads these while running
    libglvnd
    libx11
    libxcursor
    libxi
    libxkbcommon
    libxkbcommon-x11
    wayland
)
optdepends=(
    'polkit: set up the service from the app'
    'xdg-utils: open the problem report page from the terminal'
)
provides=(unhush)
conflicts=(unhush)
backup=(etc/xdg/autostart/unhush-tray.desktop)
install=unhush.install
options=(!strip !debug)
source=(unhush.service unhush.desktop)
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/unhush-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/unhush-linux-arm64.tar.gz")
sha256sums=('1c2fa58028895e6b1935531e23aad807cf98ae44618bde8c25bfe7c97095051b'
            'f66761beb82c4eea5491673e8c15c180a9a6dbc294dcd31c6854b41318f2b609')
sha256sums_x86_64=('1f594e59b9900fc38b03b4395320dc1e7dbcbfce7c2b2022dc87aea4e5996aea')
sha256sums_aarch64=('cb925ecdbb859ad770aa6e1026a94e9e9fa8cc403d5a285c9d2704a36552f931')

package() {
    local files; files=$(echo unhush-linux-*/files)
    local lib="$pkgdir/usr/lib/unhush"
    install -Dm755 "$files"/unhush{,-service,-app} -t "$lib/"
    install -d "$pkgdir/usr/bin"
    ln -s /usr/lib/unhush/unhush{,-app} "$pkgdir/usr/bin/"

    # The engine comes from the zapret2 package
    install -d "$lib/engine/lua"
    ln -s /opt/zapret2/nfq2/nfqws2 "$lib/engine/nfqws2"
    ln -s /opt/zapret2/lua/zapret-{lib,antidpi}.lua "$lib/engine/lua/"
    install -Dm644 "$files/engine/lua/zapret-gui.lua" -t "$lib/engine/lua/"

    install -Dm644 unhush.service -t "$pkgdir/usr/lib/systemd/system/"
    install -Dm644 unhush.desktop -t "$pkgdir/usr/share/applications/"
    # Tray icon at login; it does not start the service
    install -d "$pkgdir/etc/xdg/autostart"
    sed 's/^Exec=.*/& --login/; $a NoDisplay=true' unhush.desktop > "$pkgdir/etc/xdg/autostart/unhush-tray.desktop"
    install -Dm644 "$files"/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/unhush.png"
    install -Dm644 "$files"/icon.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/unhush.svg"
    install -Dm644 "$files"/LICENSE "$files"/THIRD-PARTY.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}
