# Maintainer: Kosava <https://github.com/Kosava>

pkgname=wavepanel-qt
pkgver=0.15.0
pkgrel=1
pkgdesc="Modular, themeable tint2-like panel for labwc, Openbox, WaveWM and others (Wayland and X11) — C++/Qt6/QML"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/WavePanel"
license=('GPL-3.0-or-later')
depends=(
    'gcc-libs' 'glibc'
    'qt6-base'
    'qt6-declarative'
    'qt6-svg'               # SVG icons
    'qt6-wayland'
    'layer-shell-qt'        # Wayland: wlr-layer-shell
    'wayland'               # Wayland: window list for the taskbar
    'libxcb'                # X11: dock window and strut
    'tomlplusplus'
)
makedepends=('cmake' 'ninja' 'qt6-tools')     # qt6-tools: lrelease for the translations
optdepends=(
    'libpulse: volume plugin (pactl; works with pipewire-pulse too)'
    'wireplumber: volume plugin through wpctl, if there is no pactl'
    'networkmanager: network name, signal strength and Wi-Fi switch'
    'network-manager-applet: the "Edit connections…" button'
    'pavucontrol: the "Sound settings…" button'
    'xorg-setxkbmap: setting keyboard layouts from the keyboard plugin (X11)'
    'libnotify: notification when the battery is almost empty'
    'swaylock: screen locking from the menu (Wayland)'
    'i3lock: screen locking from the menu (X11)'
    'xdg-utils: the "Open folder" button in the theme editor'
    'picom: transparency and rounded corners on X11 (Openbox)'
    'inter-font: font used by most themes'
    'ttf-jetbrains-mono: font for the Blocks theme'
    'papirus-icon-theme: nice icons'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# For a new tag: `updpkgsums && makepkg --printsrcinfo > .SRCINFO`
sha256sums=('f5525660dfd24d81fff8534aac6cdedb59f23fade1ca8c03ff0ada6254ddcbcd')

build() {
    # GitHub names the folder after the repository (WavePanel-0.15.0)
    cmake -S "$srcdir"/[Ww]ave[Pp]anel-"$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
