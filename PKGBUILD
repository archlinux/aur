# Maintainer: Gabriel Kaszewski <gabrielkaszewski@gmail.com>
pkgname=k-shrink
pkgver=1.1.0
pkgrel=1
pkgdesc="Wayland clipboard daemon that automatically compresses copied images"
arch=('x86_64' 'aarch64')
url="https://github.com/GKaszewski/k-shrink"
license=('MIT')
depends=('wayland')
makedepends=('rust' 'cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('f91561845c588da5503ba38705a3f1640f4b34cc0c140a3d42224865119c1afa')

build() {
    cd "$pkgname-$pkgver"
    cargo build --release --locked
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 "target/release/k-shrink" "$pkgdir/usr/bin/k-shrink"

    # systemd user service (AUR path uses /usr/bin/k-shrink)
    install -Dm644 "contrib/k-shrink.service" "$pkgdir/usr/lib/systemd/user/k-shrink.service"
    sed -i 's|%h/.cargo/bin/k-shrink|/usr/bin/k-shrink|' \
        "$pkgdir/usr/lib/systemd/user/k-shrink.service"

    # man page
    install -Dm644 "man/k-shrink.1" "$pkgdir/usr/share/man/man1/k-shrink.1"
    gzip -9 "$pkgdir/usr/share/man/man1/k-shrink.1"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
