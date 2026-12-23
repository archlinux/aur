# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=wasmline-ui-bin
pkgver=1.1.1
pkgrel=1
pkgdesc='AOT build, compatibility matrix and Wasm analysis platform for wasmline (prebuilt)'
arch=('x86_64')
url='https://github.com/wasm-dev/wasmline-ui'
license=('Apache-2.0')
provides=('wasmline-ui')
conflicts=('wasmline-ui')
source=("$url/releases/download/v$pkgver/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('116aa95c79802c4fc4c281bc2be3d6ed4b80b2878c0f13781b971986b361c91c')
noextract=("wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
options=('!strip' '!debug')

package() {
    # 原样安装 CI 产出的 release 压缩包中的单文件二进制，不再二次编译。
    bsdtar -xf "$srcdir/wasmline-ui-v$pkgver-x86_64-unknown-linux-gnu.tar.gz" -C "$srcdir"
    install -Dm755 "$srcdir/wasmline-ui" "$pkgdir/usr/bin/wasmline-ui"
}