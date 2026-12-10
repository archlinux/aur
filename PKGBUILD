# Maintainer: RamazanBerk20 <119219364+RamazanBerk20@users.noreply.github.com>
pkgname=erazer-control-git
pkgver=0.1.0.r0.g80254a3
pkgrel=1
pkgdesc="Keyboard RGB lighting app and 'erazer' CLI for the Medion Erazer Beast 18 X1 (unofficial, git version)"
arch=('x86_64')
url="https://github.com/RamazanBerk20/erazer-beast-linux"
license=('MIT')
depends=('qt6-base' 'libxkbcommon' 'hicolor-icon-theme' 'gcc-libs' 'glibc')
makedepends=('git' 'cmake' 'ninja' 'pkgconf')
optdepends=('nvidia-utils: GPU and VRAM usage in the system overview')
provides=('erazer-control')
conflicts=('erazer-control')
source=("erazer-beast-linux::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd erazer-beast-linux
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cmake -S erazer-beast-linux/app -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DINSTALL_UDEV_RULE=ON
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 erazer-beast-linux/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
