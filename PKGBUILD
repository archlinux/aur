# Maintainer: Megaguy32 <https://github.com/Megaguy32>
pkgname=m3ga-panopticon
pkgver=0.0.4
pkgrel=1
pkgdesc='Recursive photo overview and pixel-exact viewer for KDE Plasma'
arch=(x86_64)
url='https://github.com/Megaguy32/m3ga-panopticon'
license=(GPL-3.0-or-later)
depends=(
  qt6-base qt6-declarative qt6-svg pcre2
  kirigami kdeclarative qqc2-desktop-style breeze-icons hicolor-icon-theme
  kio kxmlgui kconfig kcoreaddons kiconthemes kcompletion kwidgetsaddons kjobwidgets
)
optdepends=(
  'qt6-imageformats: WebP, TIFF and more image formats'
  'kimageformats: AVIF, HEIF, JPEG XL, PSD, RAW and more image formats'
)
makedepends=(cargo cmake ninja extra-cmake-modules git corrosion)
# The Rust core is a static library; makepkg's default LTO flags do not apply to it
options=(!lto)
# CXX-Qt's CMake helper is pinned to the commit CMakeLists.txt asks for; Corrosion comes from the repositories
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'cxx-qt-cmake::git+https://github.com/KDAB/cxx-qt-cmake.git#commit=64e63f560737b3b7f85ef8267c5918e4b8176d5a')
sha256sums=('2da9d447ed7da8a0a21e114514316873e15d9912cb4eb67d5ea8c9ad21f7ceb6'
            'SKIP')

prepare() {
  # Rust dependencies (a pinned CXX-Qt commit) are fetched once, into the build folder
  export CARGO_HOME="$srcdir/cargo-home"
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  export CARGO_HOME="$srcdir/cargo-home"
  # Rust embeds source paths in panic messages: keep the build folder out of the package
  export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/build --remap-path-prefix=$CARGO_HOME=/cargo"
  # Release explicitly: the Rust core is built with Cargo's release profile only for Release
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DFETCHCONTENT_SOURCE_DIR_CXXQT="$srcdir/cxx-qt-cmake" \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON
  cmake --build build
}

check() {
  # The end-to-end UI test, headless and with throwaway settings
  XDG_CONFIG_HOME="$srcdir/test-config" XDG_DATA_HOME="$srcdir/test-data" \
    QT_QPA_PLATFORM=offscreen build/bin/m3ga-panopticon --self-test
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
