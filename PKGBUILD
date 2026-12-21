# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui
pkgver=0.1.8
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline'
arch=('x86_64' 'aarch64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
makedepends=('cargo' 'nodejs' 'npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('aa389a07da558b673c9814d457db0795d3e5c0468ea22a3b17064312aff5d5fc')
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