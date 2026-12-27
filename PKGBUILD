# Maintainer: Collen Jones <collenjones@gmail.com>
pkgname=goose-lang
pkgver=2026.6
pkgrel=2
pkgdesc="Memory-safe systems language with no heap allocator, GC, or lifetime annotations"
arch=('x86_64' 'aarch64')
url="https://github.com/aardappel/goose"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('cmake')
optdepends=('gcc: goose build (native executables)'
  'git: fetching packages into ~/.goose')
conflicts=('goose' 'goose-bin' 'goose-cli' 'goose-cli-bin' 'goose-desktop' 'liamstask-goose-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('310b99af2f80c3ec87417c8e3141dd89735492a56730366a0dee119d2910f0e9')

build() {
  cmake -S "goose-$pkgver" -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DGOOSE_BUILTIN_LIBS="" \
    -DGOOSE_VERSION="v$pkgver" \
    -DGOOSE_TCC_LIB_PATH="/usr/lib/$pkgname/tcclib" \
    -DGOOSE_STDLIB_PATH="/usr/lib/$pkgname/stdlib"
  cmake --build build
}

package() {
  local dest="$pkgdir/usr/lib/$pkgname"
  install -Dm755 build/goose "$dest/goose"
  cp -r build/tcclib "$dest/tcclib"
  cp -r "goose-$pkgver/stdlib" "$dest/stdlib"
  install -dm755 "$pkgdir/usr/bin"
  ln -s "/usr/lib/$pkgname/goose" "$pkgdir/usr/bin/goose"
  install -Dm644 "goose-$pkgver/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
