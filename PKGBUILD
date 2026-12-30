# Maintainer: Nikolas Koesling <nikolas@koesling.info>

pkgname=ncfuse-dolphin
pkgver=0.4.1
pkgrel=1
pkgdesc='Dolphin integration for ncfuse: keep on device / free up space menu and sync state emblems'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/nikolask-source-apps/ncfuse'
license=('GPL-3.0-only')
depends=('ncfuse' 'dolphin' 'kio' 'qt6-base' 'hicolor-icon-theme' 'glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'git')
source=("git+https://gitlab.com/nikolask-source-apps/ncfuse.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
  cmake -S ncfuse/contrib/dolphin/plugin -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 ncfuse/contrib/dolphin/plugin/README.md \
    "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 ncfuse/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
