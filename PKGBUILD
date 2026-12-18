# Maintainer: unfoundfrog
pkgname=aviary
pkgver=0.1.0
pkgrel=1
pkgdesc='Run multiple NetBird connections at once and switch the NetBird UI between them'
arch=('x86_64' 'aarch64')
url='https://github.com/Fr0g-Not-Found/aviary'
license=('MIT')
depends=('glibc' 'netbird' 'iproute2' 'polkit' 'util-linux')
optdepends=('systemd: manage NetBird services'
            'glib2: switch the NetBird UI over D-Bus'
            'netbird-ui: open the official NetBird desktop client for a selected instance')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('c949b4dcd6e9cc1aa063eaa0ad90099a58d0b30ba64f97edf7a122bff108b10f')

build() {
    cd "$srcdir/${url##*/}-$pkgver"
    export GOTOOLCHAIN=local GOPROXY=off
    go build -trimpath -buildmode=pie -buildvcs=false -mod=readonly \
        -ldflags="-linkmode=external -extldflags '$LDFLAGS'" -o aviary ./cmd/aviary
}

check() {
    cd "$srcdir/${url##*/}-$pkgver"
    GOTOOLCHAIN=local GOPROXY=off go test -mod=readonly ./...
}

package() {
    cd "$srcdir/${url##*/}-$pkgver"
    install -Dm755 aviary "$pkgdir/usr/bin/aviary"
    install -Dm644 packaging/arch/aviary.rules "$pkgdir/usr/share/polkit-1/rules.d/50-aviary.rules"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
