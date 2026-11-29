# Maintainer: IovAnto <iovine.antonio44@gmail.com>
pkgname=dns-switcher
pkgver=0.3.0
pkgrel=1
pkgdesc="TUI application for real-time DNS switching on Linux"
arch=('x86_64')
url="https://github.com/IovAnto/dns-switcher"
license=('MIT')
depends=('iwd' 'systemd' 'polkit')
makedepends=('rust' 'cargo')
source=("$pkgname-$pkgver.tar.gz::https://github.com/IovAnto/dns-switcher/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e027309b585732ff715ef55e4ebe86f1300bed1275db9d4f8fbd854f2e54baf4')

build() {
    cd "$pkgname-$pkgver"
    cargo build --release --locked
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/dns-switcher" "$pkgdir/usr/bin/dns-switcher"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
