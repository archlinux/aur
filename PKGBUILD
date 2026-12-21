# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui-bin
pkgver=0.1.9
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline (prebuilt)'
arch=('x86_64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
provides=('wasmline-ui')
conflicts=('wasmline-ui')
source=("$url/releases/download/v$pkgver/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('b21ab4dbf63725cd1e9f0bb17f1e7649037504c4a4be1a916e90db16907318fe')
noextract=("wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
options=('!strip' '!debug')

package() {
    # 原样安装 CI 产出的 release 压缩包中的单文件二进制，不再二次编译。
    bsdtar -xf "$srcdir/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz" -C "$srcdir"
    install -Dm755 "$srcdir/wasmline-ui" "$pkgdir/usr/bin/wasmline-ui"
}