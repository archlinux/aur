# Maintainer: chaoticdev
pkgname=magicpodscore
pkgver=2.0.14
pkgrel=1
pkgdesc="A command-line utility for managing AirPods, Beats, and Galaxy Buds."
arch=('x86_64')
url="https://github.com/steam3d/MagicPodsCore"
license=('GPL-3.0-only')
depends=(
  'libpulse'
  'bluez-libs'
  'glibc'
  'systemd-libs'
  'zlib'
  'openssl'
  'ffmpeg'
)
makedepends=(
  'cmake'
  'git'
  'ninja'
)
checkdepends=()
optdepends=()
provides=('magicpodscore')
conflicts=('magicpodscore-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/steam3d/MagicPodsCore/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('74666f2e41f976633dfb1628e9b56deda4a36cf1d3228f587e0440b5ed31cf7c')

build() {
  cd "$srcdir/MagicPodsCore-$pkgver"
  cmake -B build -S . -DCMAKE_BUILD_TYPE=Release -G Ninja
  cmake --build build
}

package() {
  cd "$srcdir/MagicPodsCore-$pkgver"

  install -Dm755 build/magicpodscore "$pkgdir/usr/bin/magicpodscore"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
