# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui-bin
pkgver=1.0.1
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline (prebuilt)'
arch=('x86_64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
provides=('wasmline-ui')
conflicts=('wasmline-ui')
source=("$url/releases/download/v$pkgver/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('f38c4975eac623cea61cbf83e304d38037278b193a597ec5be734a9595d02e18')
noextract=("wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
options=('!strip' '!debug')

package() {
    # 原样安装 CI 产出的 release 压缩包中的单文件二进制，不再二次编译。
    bsdtar -xf "$srcdir/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz" -C "$srcdir"
    install -Dm755 "$srcdir/wasmline-ui" "$pkgdir/usr/bin/wasmline-ui"
}