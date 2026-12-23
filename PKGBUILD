# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=noodle
pkgver=1.1.2
pkgrel=1
pkgdesc="A delicious REST client for your terminal"
arch=(x86_64 aarch64)
url="https://github.com/wilfredinni/noodle"
license=(Apache-2.0)
depends=(glibc icu)
makedepends=(bun)
options=(!strip !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('a4bd963d607254c8fb2c629e947a9cf79b2ef524e646d9b1c6f59fe357f0bb18')

prepare() {
    cd "$pkgname-$pkgver"
    export BUN_INSTALL_CACHE_DIR="$srcdir/bun-cache"
    bun install --frozen-lockfile --ignore-scripts
}

build() {
    cd "$pkgname-$pkgver"
    export BUN_INSTALL_CACHE_DIR="$srcdir/bun-cache"
    bun scripts/build-schema-validator.ts
    bun run build:bin
}

# check() {
#     cd "$pkgname-$pkgver"
# }

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 noodle -t "$pkgdir/usr/bin/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}

