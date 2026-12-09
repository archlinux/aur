# Maintainer: Alen <keri.alen@gmail.com>

pkgname=traywave
pkgver=0.4.2
pkgrel=1
pkgdesc="Internet radio player in your system tray (Qt6/C++)"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/TrayWave"
license=('MIT')
depends=(
  'gcc-libs' 'glibc'
  'qt6-base'               # Widgets, Network, DBus (SNI tray + scroll)
  'qt6-multimedia'
  'qt6-multimedia-ffmpeg'  # QMediaPlayer backend (no sound without it)
  'qt6-svg'
  'layer-shell-qt'         # tray menu/popups on wlroots Wayland (labwc, sway, Hyprland…)
  'wayland'
)
makedepends=('cmake' 'ninja')
optdepends=(
  'gnome-shell-extension-appindicator: tray icon on GNOME'
  'noto-fonts-emoji: colored emoji icons for categories and themes'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
# For a new tag: `updpkgsums && makepkg --printsrcinfo > .SRCINFO`
sha256sums=('374ccde4fc74ff00c5f077284c295cf7faf6b6e60ec52f2c846eb15fffc019cd')

build() {
  # GitHub names the folder after the repository (TrayWave-0.4.2)
  cmake -S "$srcdir"/[Tt]ray[Ww]ave-"$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$srcdir"/[Tt]ray[Ww]ave-"$pkgver"/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
