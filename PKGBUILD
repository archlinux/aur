# Maintainer: Aeldit <aeldit.66@proton.me>

pkgname=aeosd
pkgver=0.4.5
pkgrel=1
pkgdesc="An OSD for changing screen brightness"
arch=("any")
url="https://git.sr.ht/~aeldit/aeosd"
license=("GPL-2.0-only")
depends=(
    glibc
    libgcc
)
makedepends=(cargo)
source=("$url/archive/$pkgver.tar.gz")
sha256sums=("b38e304f113a95809a6c38ce915eeeb33903e7e6aaf0ef2be4b9b5f11d170f24")

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    cargo build --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -vDm755 -t "$pkgdir/usr/bin" "target/release/$pkgname"
    install -vDm644 -t "$pkgdir/usr/lib/udev/rules.d/" "90-aeosd.rules"
}
