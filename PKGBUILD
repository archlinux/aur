# Maintainer: BonnyAD9 (Bonny4)
pkgname=thedit
pkgver=0.1.3
pkgrel=1
pkgdesc="Hexdump and interactive hex viewer with familiar controls."
arch=(x86_64)
url="https://bonnyad9.github.io/uamp/"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'luajit')
makedepends=(cargo)
optdepends=()
provides=()
source=("https://github.com/BonnyAD9/thedit/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('624fec63ab562097fb5527864b21a42e705c84d8df4a950d4b2a48d1a0cca146')
options=('!debug')

build() {
    cd "thedit-$pkgver"
    env
    cargo build -r
}

package() {
    cd "thedit-$pkgver"
    
    I_DIR="$pkgdir/usr/bin"
    mkdir -p "$I_DIR"
    cp "target/release/thedit" "$I_DIR/thedit"
}
