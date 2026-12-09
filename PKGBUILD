# Maintainer: Kosava <https://github.com/Kosava>

pkgname=wavepanel-qt-git
_pkgname=wavepanel-qt
pkgver=0.15.0.r0.g0000000
pkgrel=1
pkgdesc="Modular, themeable tint2-like panel for labwc, Openbox, WaveWM and others (Wayland and X11) — C++/Qt6/QML (latest main)"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/WavePanel"
license=('GPL-3.0-or-later')
provides=("wavepanel-qt=${pkgver%%.r*}")
conflicts=('wavepanel-qt')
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
makedepends=('cmake' 'ninja' 'qt6-tools' 'git')     # qt6-tools: lrelease for the translations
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
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
    cd "$_pkgname"
    # v0.15.0-12-gabc1234 → 0.15.0.r12.gabc1234; without tags: <CMake version>.r<commits>.g<hash>
    git describe --long --tags --abbrev=7 --match 'v*' 2>/dev/null | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g' ||
        printf '%s.r%s.g%s' "$(grep -Po 'project\(wavepanel-qt VERSION \K[0-9.]+' CMakeLists.txt)" \
            "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
    cmake -S "$_pkgname" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
