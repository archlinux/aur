pkgname=wl-gammactl-rust
pkgver=0.2.5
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
sha256sums=('9fb965734e3f6104cd68837f73bf68874c8cc29aa7c848a2da654d8787fad704')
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
