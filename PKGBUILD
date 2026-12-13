# Maintainer: Praneeth Ashok Kumar <your-email at example dot com>
pkgname=nexus-shell
pkgver=0.1.0
pkgrel=1
pkgdesc="NEXUS Shell: a standalone Wayland desktop built around NEXUS, using KWin as compositor"
arch=('x86_64' 'aarch64')
url="https://github.com/praneethashok14/nexus-shell"
license=('MIT')
depends=('kwin' 'xorg-xwayland' 'qt6-base' 'qt6-declarative' 'qt6-wayland' 'qt6-svg'
         'layer-shell-qt' 'kconfig' 'kded' 'dbus' 'systemd'
         'xdg-desktop-portal-kde' 'polkit-kde-agent' 'powerdevil'
         'nexus-hub>=1.0.2')
makedepends=('git' 'cmake' 'extra-cmake-modules')
optdepends=('plasma-integration: KDE apps keep their Breeze look and file dialogs'
            'breeze: window decorations and cursor theme'
            'breeze-icons: icon theme'
            'kscreen: Display Settings from the desktop menu'
            'systemsettings: KDE settings until NEXUS Settings is ready'
            'konsole: terminal from the desktop menu'
            'dolphin: file manager')
source=("$pkgname::git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

build() {
  cmake -B build -S "$pkgname" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
