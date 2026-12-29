# Maintainer: kashyap <ksukshavasi@gmail.com>
pkgname=pinel
pkgver=0.12.0
pkgrel=1
pkgdesc="(somewhat) fast text editor written in rust (stable release)"
arch=('x86_64' 'aarch64')
url="https://github.com/kashsuks/Pinel"
license=('GPL3')
depends=('alsa-lib')
makedepends=('rust' 'cargo')
provides=('pinel')
conflicts=('pinel' 'pinel-dev')
source=("$pkgname-$pkgver.tar.gz::https://github.com/kashsuks/Pinel/archive/refs/tags/v0.12.0.tar.gz")
sha256sums=('403ae8d222eba667adf29bae82cffab11f2f4c406e39170dd2a50bd5d31b0999')

build() {
    cd "$srcdir"/Pinel-*
    release_version="v0.12.0"
    release_version="${release_version#v}"
    sed -i "0,/^version = /s/^version = .*/version = \"$release_version\"/" Cargo.toml
    cargo build --release
}

package() {
    cd "$srcdir"/Pinel-*
    install -Dm755 "target/release/pinel" "$pkgdir/usr/bin/pinel"
}
