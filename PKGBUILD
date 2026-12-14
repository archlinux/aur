# Maintainer: Alexander Björk <aur.operator320@passmail.net>
pkgname=viiper
pkgver=0.10.0
pkgrel=1
pkgdesc="Virtual Input over IP Emulator - VIIPER is a tool to create virtual input devices using USBIP"
arch=('x86_64')
url="https://github.com/Alia5/VIIPER"
license=('GPL-3.0-or-later')
depends=('usbip')
makedepends=('go')
provides=('viiper')
conflicts=('viiper-bin' 'viiper-git')
options=('!debug')
install=viiper.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "viiper.service"
        "viiper.install")
sha256sums=('2adaffda2cb1f253c725f55b597a9649781632599de36b19a18f596f8865b833'
            '833ca72bffbdb39a85ce0bc4505d13d4e8ef4d9c9ffeec2591d3d19e1b352903'
            '77b1ca9502d662c52607d5af4ed3ec16b38457e63ba7216dd8fc1d01fef52608')

prepare() {
    cd "VIIPER-$pkgver"
    export GOPATH="$srcdir/gopath"
    export GOFLAGS="-modcacherw"
    go mod download
    cp LICENSE.txt internal/install/bundle/licenses.txt
}

build() {
    cd "VIIPER-$pkgver"
    export CGO_ENABLED=0
    export GOPATH="$srcdir/gopath"
    export GOFLAGS="-trimpath -mod=readonly -modcacherw"
    mkdir -p dist
    go build -tags release \
        -ldflags "-s -w -X github.com/Alia5/VIIPER/meta.Version=v$pkgver -X github.com/Alia5/VIIPER/meta.Commit=84adecb" \
        -o dist/viiper ./cmd/viiper
}

package() {
    cd "VIIPER-$pkgver"
    install -Dm755 "dist/viiper" "$pkgdir/usr/bin/viiper"
    install -Dm644 "../viiper.service" "$pkgdir/usr/lib/systemd/system/viiper.service"
    install -Dm644 "LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
