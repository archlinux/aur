# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline (prebuilt)'
arch=('x86_64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
provides=('wasmline-ui')
conflicts=('wasmline-ui')
source=("$url/releases/download/v$pkgver/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('891041f63b17c339b3dd3ab5539560fa0e892f4a116c905e054a7fd2237a411d')
noextract=("wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
options=('!strip' '!debug')

package() {
    # 原样安装 CI 产出的 release 压缩包中的单文件二进制，不再二次编译。
    bsdtar -xf "$srcdir/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz" -C "$srcdir"
    install -Dm755 "$srcdir/wasmline-ui" "$pkgdir/usr/bin/wasmline-ui"
}