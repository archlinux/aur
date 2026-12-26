# Maintainer: Tim Palpant <tim@palpant.us>

pkgname=kadenza
pkgver=0.4.3
pkgrel=2
pkgdesc="Native Apple Music client built with Qt 6 and Kirigami"
# electron45-castlab-bin is only packaged for x86_64.
arch=('x86_64')
url="https://github.com/timpalpant/kadenza"
license=('GPL-3.0-or-later')
# electron45-castlab is Electron with Widevine support, which full playback
# needs. The electron packages in the official repositories have no CDM, so
# with them Kadenza would be limited to 30-second previews.
# qqc2-desktop-style provides the "org.kde.desktop" Qt Quick style, which draws
# controls with the user's own widget style and colors. Kadenza selects it by
# default and does not start if it is missing.
depends=(
  'electron45-castlab' 'glibc' 'hicolor-icon-theme' 'kconfig' 'kcoreaddons'
  'kdbusaddons' 'kglobalaccel' 'ki18n' 'kirigami' 'knotifications' 'libgcc'
  'libstdc++' 'qqc2-desktop-style' 'qt6-base' 'qt6-declarative' 'qt6-svg'
)
makedepends=('cmake' 'ninja')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('2890b58a7398c8ee26e955c6072b2e846ad95875647637a16c08fa66329797b3')

prepare() {
  cd "$pkgname-$pkgver"
  # Kadenza prefers the sidecar in its own source tree when that exists, which
  # is meant for development. AUR helpers keep the build directory around, so
  # without this the installed program would run code from there.
  sed -i 's|KADENZA_SOURCE_SIDECAR=".*/sidecar"|KADENZA_SOURCE_SIDECAR="/usr/share/kadenza/sidecar"|' \
    CMakeLists.txt
  grep -q 'KADENZA_SOURCE_SIDECAR="/usr/share/kadenza/sidecar"' CMakeLists.txt
}

build() {
  cmake -B build -S "$pkgname-$pkgver" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DBUILD_TESTING=ON \
    -Wno-dev
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure --no-tests=error
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
