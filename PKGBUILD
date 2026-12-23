# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui
pkgver=1.1.4
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline'
arch=('x86_64' 'aarch64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
makedepends=('cargo' 'nodejs' 'npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0f1e0b1c95db376d52b9c7c93ff96a6e969c445c23a908d35ccaf3f8764ab019')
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