# Maintainer: Luis Martinez <aur at lmartinez dot dev>

pkgname=noodle
pkgver=1.2.0
pkgrel=1
pkgdesc="A delicious REST client for your terminal"
arch=(x86_64 aarch64)
url="https://github.com/noodle-rest/noodle"
license=(Apache-2.0)
depends=(glibc icu)
makedepends=(bun)
options=(!strip !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('fa4862cda53ee7dbc41ea8dfe21b658c1249aff9d6cb6acd07980a4737ba67b3')

prepare() {
    cd "$pkgname-$pkgver"
    sed -i 's/ --trim / /' package.json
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

