# Maintainer: BonnyAD9 (Bonny4)
pkgname=uamp
pkgver=0.7.11
pkgrel=1
pkgdesc="Universal Advanced Music Player written in rust."
arch=(x86_64)
url="https://bonnyad9.github.io/uamp/"
license=('GPL-3.0-or-later')
depends=(alsa-lib glibc hicolor-icon-theme libgcc)
makedepends=(cargo)
optdepends=()
provides=()
source=("https://github.com/BonnyAD9/uamp/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('11eb5bd71bab8b9d27773548abad464711cad42226e9ef548ae7eb8f7ec6dc47')
options=('!debug')

build() {
    cd "uamp-$pkgver"
    cargo build --features no-self-update -r
}

package() {
    cd "uamp-$pkgver"
    
    target/release/uamp internal install --root "$pkgdir"
}
