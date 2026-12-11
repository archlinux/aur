pkgname=wl-gammactl-rust
pkgver=0.2.4
pkgrel=1
pkgdesc="Change contrast, brightness, gamma, saturation & color temperature on Wayland"
arch=('x86_64')
url="https://github.com/Lecer69/wl-gammactl-rust"
license=('Unlicense')
depends=('wayland')
optdepends=('libkscreen: KDE Plasma support (kscreen-doctor)')
makedepends=('cargo')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/Lecer69/$pkgname/archive/v$pkgver.tar.gz")
sha256sums=('ebd1c339dd671e1553bdc74440bc4d7ec0bebecc435af060b9567708c24e37a6')
options=('!debug')

build() {
    cd "$pkgname-$pkgver"
    cargo build --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/$pkgname "$pkgdir/usr/bin/$pkgname"
    install -Dm644 "$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
    install -Dm644 "$pkgname.png" "$pkgdir/usr/share/pixmaps/$pkgname.png"
}
