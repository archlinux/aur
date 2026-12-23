# Maintainer: instantOS <hello@instantos.io>
pkgname=instantwm-bin
_pkgname=instantwm
pkgver=0.11.0
pkgrel=1
pkgdesc="A tiling window manager for X11 and Wayland (prebuilt binary)"
arch=('x86_64')
url="https://instantos.io"
license=('MIT')
# Match the source package's epoch for versioned dependencies.
provides=("$_pkgname=1:$pkgver")
conflicts=('instantwm')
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
source=(
    "$_pkgname-$pkgver.tar.gz::https://github.com/instantOS/instantWM/archive/refs/tags/v$pkgver.tar.gz"
    "https://github.com/instantOS/instantWM/releases/download/v$pkgver/$_pkgname-x86_64-unknown-linux-gnu-v$pkgver.tgz"
)
sha256sums=('49c350ec794b8fbad5e01abc5d39a399abc18f209ce60e3196ba270d443b92f6'
            '9d7fa5807c8b6d399b22342fe7e737c0086120808a59fcc5324e0ad0159ee375')

package() {
    cd "instantWM-$pkgver"

    install -Dm755 "$srcdir/$_pkgname-x86_64-unknown-linux-gnu-v$pkgver/instantwm" "$pkgdir/usr/bin/instantwm"
    install -Dm755 "$srcdir/$_pkgname-x86_64-unknown-linux-gnu-v$pkgver/instantwmctl" "$pkgdir/usr/bin/instantwmctl"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    install -Dm755 scripts/startinstantos "$pkgdir/usr/bin/startinstantos"
    install -Dm644 utils/instantwm-x11.desktop "$pkgdir/usr/share/xsessions/instantwm.desktop"
    install -Dm644 utils/instantwm-wayland.desktop "$pkgdir/usr/share/wayland-sessions/instantwm-wayland.desktop"

    install -Dm644 utils/instantwm-wayland-debug.desktop "$pkgdir/usr/share/wayland-sessions/instantwm-debug.desktop"
    install -Dm755 scripts/instantwm-debug.sh "$pkgdir/usr/bin/instantwm-debug"

    install -Dm644 resources/instantwm-portals.conf "$pkgdir/usr/share/xdg-desktop-portal/instantwm-portals.conf"
    install -Dm644 resources/instantwm.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/instantwm.portal"
    install -Dm644 resources/instantwm-session.target "$pkgdir/usr/lib/systemd/user/instantwm-session.target"
}
