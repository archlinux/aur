# Maintainer: Nikolas Koesling <nikolas@koesling.info>

pkgname=ncfuse-status
pkgver=0.4.1
pkgrel=1
pkgdesc='State window of the ncfuse tray applet'
arch=('x86_64' 'aarch64')
url='https://gitlab.com/nikolask-source-apps/ncfuse'
license=('GPL-3.0-only')
depends=('ncfuse' 'qt6-base' 'qt6-declarative' 'layer-shell-qt' 'glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'git')
optdepends=('qqc2-desktop-style: Plasma look')
source=("git+https://gitlab.com/nikolask-source-apps/ncfuse.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
  cmake -S ncfuse/contrib/status -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 ncfuse/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
