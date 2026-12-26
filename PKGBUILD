# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-motorbridge-smart-servo
pkgver=0.0.4
pkgrel=1
pkgdesc="Python bindings for MotorBridge serial bus smart servos"
arch=('x86_64')
url="https://github.com/motorbridge/motorbridge-smart-servo"
license=('MIT')
depends=(python glibc libgcc)
makedepends=(cargo maturin python-installer)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "MIT.txt::https://raw.githubusercontent.com/spdx/license-list-data/8ef412df51e71cd92dafdf837676973375627222/text/MIT.txt")
sha256sums=('25268757cfd65020f71ac27818eab9906e744dc0dcb757aa8e9ee590fd474ce3'
            'b05785f9f18e6716bab63424b11454513b9943a222595b70411009202fc592b5')

prepare() {
    cd "motorbridge-smart-servo-$pkgver"
    cargo fetch --locked
}

build() {
    cd "motorbridge-smart-servo-$pkgver/bindings/python"
    maturin build --release --frozen --interpreter python --out dist
}

check() {
    cd "motorbridge-smart-servo-$pkgver"
    cargo test --frozen --release -p smart_servo_core -p smart_servo_vendor_fashionstar
}

package() {
    cd "motorbridge-smart-servo-$pkgver"
    python -m installer --destdir="$pkgdir" bindings/python/dist/*.whl
    # Upstream declares MIT in the workspace manifest but omits the license text.
    install -Dm644 "$srcdir/MIT.txt" "$pkgdir/usr/share/licenses/$pkgname/MIT.txt"
    install -Dm644 Cargo.toml "$pkgdir/usr/share/licenses/$pkgname/Cargo.toml"
}
