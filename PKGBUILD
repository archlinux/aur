# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=noodle
pkgver=1.1.1
pkgrel=1
pkgdesc="A delicious REST client for your terminal"
arch=(x86_64 aarch64)
url="https://github.com/wilfredinni/noodle"
license=(Apache-2.0)
depends=(glibc icu)
makedepends=(bun)
options=(!strip !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('903cdfb577b6138699d8136b8cc9ab3279df80b219aa20b08263738af53cb878')

prepare() {
    cd "$pkgname-$pkgver"
    export BUN_INSTALL_CACHE_DIR="$srcdir/bun-cache"
    bun install --frozen-lockfile --ignore-scripts
}

build() {
    cd "$pkgname-$pkgver"
    export BUN_INSTALL_CACHE_DIR="$srcdir/bun-cache"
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

