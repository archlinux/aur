# Maintainer: BonnyAD9 (Bonny4)
pkgname=makemake
pkgver=2.2.3
pkgrel=1
pkgdesc="Program for creating and using folder templates, written in rust"
arch=(x86_64)
url="https://github.com/BonnyAD9/makemake-rs"
license=('MIT')
depends=(glibc libgcc)
makedepends=(git cargo)
optdepends=()
provides=(makemake)
backup=()
source=("https://github.com/BonnyAD9/makemake-rs/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('852e71cc2a8ec23b894f3260d30319da7b5379789813c0752023fa6c16de9615')
options=('!debug')

build() {
    cd "makemake-rs-$pkgver"
    cargo build -r
}

package() {
    cd "makemake-rs-$pkgver"
    I_DIR="$pkgdir/usr/bin"
    mkdir -p "$I_DIR"
    cp "target/release/makemake" "$I_DIR/makemake"

    I_DIR="$pkgdir/usr/share/man/man7"
    mkdir -p "$I_DIR"
    cp "useful_stuff/man-page/makemake.7" "$I_DIR/makemake.7"

    I_DIR="$pkgdir/usr/share/licenses/makemake"
    mkdir -p "$I_DIR"
    cp "LICENSE" "$I_DIR/LICENSE"
}
