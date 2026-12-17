# Maintainer: PacmanicS <234399792+pacmanics@users.noreply.github.com>
pkgname=tuxync
pkgver=1.0.0
pkgrel=1
url="https://github.com/pacmanics/tuxync"
pkgdesc="Multi-computer software KVM for Linux – share a keyboard, mouse, clipboard and files over Wi-Fi or Ethernet"
arch=('x86_64')
license=('GPL-3.0-or-later')
depends=('hicolor-icon-theme' 'libgcc' 'libstdc++' 'glibc' 'libx11' 'libei' 'libxi' 'libxres' 'libxcb' 'libxtst' 'openssl' 'qt6-base' 'qt6-svg')
makedepends=('cmake' 'ninja')
optdepends=('xdg-desktop-portal: Wayland input with a compatible desktop portal backend'
            'polkit: authorize changes to local UFW rules'
            'ufw: configure LAN access from Network settings')
checkdepends=('cjs' 'dbus' 'qt6-wayland' 'python' 'python-dbus' 'python-gobject' 'xorg-server-xvfb' 'python-xlib')
source=("$url/releases/download/v$pkgver/Tuxync-$pkgver.tar.gz")
sha256sums=('45f815ffdb7438356217f77a2e045beb577a86da8a7d07d9108471fbdeac48d6')
options=('!lto' '!debug' '!zipman')

build() {
    export CXXFLAGS="${CXXFLAGS//-march=native/-march=x86-64} -mtune=generic"
    cmake -S "$srcdir/Tuxync-$pkgver" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build --parallel 4
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
