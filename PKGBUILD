pkgname=akyuu
pkgver=0.6.1
pkgrel=1
pkgdesc='Anime list tracker with player and browser detection'
arch=('x86_64')
url='https://github.com/ligneo/akyuu'
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-svg' 'hicolor-icon-theme')
makedepends=('cmake' 'ninja' 'gcc' 'qt6-tools')
source=('https://github.com/ligneo/akyuu/releases/download/v0.6.1/akyuu-0.6.1-source.tar.xz')
sha256sums=('ce90369dac6724d02ee78f37094facc9fa5aca8a68b9c39020c6c443fab99e51')
build() {
  cmake -S "akyuu-0.6.1" -B build -G Ninja -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_RUNTIME_OUTPUT_DIRECTORY="$srcdir/build/bin" -DCMAKE_INSTALL_PREFIX=/usr \
    -DAKYUU_PORTABLE=OFF -DAKYUU_PACKAGE_FORMAT=arch -DAKYUU_BUILD_TESTS=ON
  cmake --build build --parallel "${BUILD_JOBS:-2}"
}
check() { ctest --test-dir build --output-on-failure; }
package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "akyuu-0.6.1/LICENSE" "$pkgdir/usr/share/licenses/akyuu/LICENSE"
}
