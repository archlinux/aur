# Maintainer: RamazanBerk20 <119219364+RamazanBerk20@users.noreply.github.com>
pkgname=erazer-control
pkgver=0.1.0
pkgrel=1
pkgdesc="Keyboard RGB lighting app and 'erazer' CLI for the Medion Erazer Beast 18 X1 (unofficial)"
arch=('x86_64')
url="https://github.com/RamazanBerk20/erazer-beast-linux"
license=('MIT')
depends=('qt6-base' 'libxkbcommon' 'hicolor-icon-theme' 'gcc-libs' 'glibc')
makedepends=('cmake' 'ninja' 'pkgconf')
optdepends=('nvidia-utils: GPU and VRAM usage in the system overview')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('06b1d9f04aa6ddeeb574fdc94f0c9cac8b7a96245a8b7893c6e934a9fad3e27b')

build() {
  cmake -S "erazer-beast-linux-$pkgver/app" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DINSTALL_UDEV_RULE=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "erazer-beast-linux-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
