# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui
pkgver=0.1.6
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline'
arch=('x86_64' 'aarch64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
makedepends=('cargo' 'nodejs' 'npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('91a4216e6d5d9bfe0f11baed6ee3b3818f698ed027262c7a00aa1c99b1ee4058')
options=('!debug')

build() {
    cd "$pkgname-$pkgver"

    # 前端产物必须先生成：rust-embed 在编译期读取 web/dist。
    (cd web && npm ci --no-audit --no-fund && npm run build)

    cargo build --release --locked -p wasmline-ui-server
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 target/release/wasmline-ui "$pkgdir/usr/bin/wasmline-ui"
}