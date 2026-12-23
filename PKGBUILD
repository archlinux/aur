# Maintainer: instantOS <hello@instantos.io>
pkgname=instantwm
pkgver=0.11.0
pkgrel=1
epoch=1
pkgdesc="A tiling window manager for X11 and Wayland"
arch=('x86_64')
url="https://instantos.io"
license=('MIT')
depends=(
    'bash'
    'gcc-libs'
    'glibc'
    'libx11'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
    'libxcursor'
    'libxinerama'
    'libxrandr'
    'libxss'
    'libxtst'
    'libxfixes'
    'libxdamage'
    'libxcomposite'
    'libxrender'
    'libxft'
    'libxi'
    'libxres'
    'libxvmc'
    'libxxf86vm'
    'libxt'
    'libxmu'
    'libxpm'
    'libxaw'
    'fontconfig'
    'freetype2'
    'libdrm'
    'mesa'
    'wayland'
    'libinput'
    'seatd'
    'libglvnd'
    'libevdev'
    'libwacom'
    'dbus'
    'systemd'
    'xorg-setxkbmap'
    'xdg-desktop-portal-wlr'
)
optdepends=('instantmenu: global shortcut approval and configuration dialogs' 'xdg-desktop-portal: application global shortcuts')
makedepends=(
    'rust'
    'cargo'
    'cmake'
    'git'
    'pkgconf'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/instantOS/instantWM/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('49c350ec794b8fbad5e01abc5d39a399abc18f209ce60e3196ba270d443b92f6')
options=('!lto')

build() {
    cd "instantWM-$pkgver"
    cargo build --release --locked
}

package() {
    cd "instantWM-$pkgver"

    # Binaries
    install -Dm755 target/release/instantwm "$pkgdir/usr/bin/instantwm"
    install -Dm755 target/release/instantwmctl "$pkgdir/usr/bin/instantwmctl"

    # License
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # X11 session
    install -Dm755 scripts/startinstantos "$pkgdir/usr/bin/startinstantos"
    install -Dm644 utils/instantwm-x11.desktop "$pkgdir/usr/share/xsessions/instantwm.desktop"

    # Wayland session
    install -Dm644 utils/instantwm-wayland.desktop "$pkgdir/usr/share/wayland-sessions/instantwm-wayland.desktop"

    # Wayland debug session
    install -Dm644 utils/instantwm-wayland-debug.desktop "$pkgdir/usr/share/wayland-sessions/instantwm-debug.desktop"
    install -Dm755 scripts/instantwm-debug.sh "$pkgdir/usr/bin/instantwm-debug"

    # Portal routing for Wayland screen sharing/screenshot support
    install -Dm644 resources/instantwm-portals.conf "$pkgdir/usr/share/xdg-desktop-portal/instantwm-portals.conf"
    install -Dm644 resources/instantwm.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/instantwm.portal"
    install -Dm644 resources/instantwm-session.target "$pkgdir/usr/lib/systemd/user/instantwm-session.target"
}
