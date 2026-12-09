# Maintainer: Alen <keri.alen@gmail.com>

pkgname=traywave-git
_pkgname=traywave
pkgver=0.4.2.r2.g98eb26b
pkgrel=1
pkgdesc="Internet radio player in your system tray (Qt6/C++) (latest main)"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosava/TrayWave"
license=('MIT')
provides=("traywave=${pkgver%%.r*}")
conflicts=('traywave')
depends=(
  'gcc-libs' 'glibc'
  'qt6-base'               # Widgets, Network, DBus (SNI tray + scroll)
  'qt6-multimedia'
  'qt6-multimedia-ffmpeg'  # QMediaPlayer backend (no sound without it)
  'qt6-svg'
  'layer-shell-qt'         # tray menu/popups on wlroots Wayland (labwc, sway, Hyprland…)
  'wayland'
)
makedepends=('cmake' 'ninja' 'git')
optdepends=(
  'gnome-shell-extension-appindicator: tray icon on GNOME'
  'noto-fonts-emoji: colored emoji icons for categories and themes'
)
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  # v0.4.2-12-gabc1234 → 0.4.2.r12.gabc1234; without tags: <CMake version>.r<commits>.g<hash>
  git describe --long --tags --abbrev=7 --match 'v*' 2>/dev/null | sed 's/^v//; s/\([^-]*-g\)/r\1/; s/-/./g' ||
    printf '%s.r%s.g%s' "$(grep -Po 'project\(traywave VERSION \K[0-9.]+' CMakeLists.txt)" \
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
  install -Dm644 "$_pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
