# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui
pkgver=1.0.4
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline'
arch=('x86_64' 'aarch64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
makedepends=('cargo' 'nodejs' 'npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e3c08a65ac3139c6966c59d72d12f1d7955307ff8ed2505fe2dd061a6b049774')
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