# Maintainer: israrkhan-cys 7israr.work@gmail.com
pkgname=radiq
pkgver=0.2.0
pkgrel=1
pkgdesc="A weapon-select-wheel-style radial application launcher for Hyprland"
arch=('x86_64')
url="https://github.com/israrkhan-cys/radiq"
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'layer-shell-qt' 'hyprland')
makedepends=('cmake' 'git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/israrkhan-cys/radiq/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e471fc2cd5df4851cb329f4d0ff56a1b5025a183447cadc8e68acffb89ec9a2d')

build() {
  cd "$pkgname-$pkgver"
  cmake -B build -S . -DCMAKE_BUILD_TYPE=Release
  cmake --build build
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 build/src/radiqd "$pkgdir/usr/bin/radiqd"
  install -Dm755 build/tools/radiqctl/radiqctl "$pkgdir/usr/bin/radiqctl"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
