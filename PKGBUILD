# Maintainer: Thien An Dang Thanh <thienandangthanh at gmail dot com>

pkgname=mender-artifact
pkgver=4.4.2
pkgrel=2
pkgdesc="Mender.io utility to work with Mender Artifacts."
arch=('x86_64')
url="https://github.com/mendersoftware/mender-artifact"
license=('Apache-2.0')
# The upstream OpenSSL binding does not compile against OpenSSL 4
depends=('glibc' 'openssl-3')
makedepends=('go')
optdepends=('e2fsprogs: inspect and modify ext4 filesystem images'
            'mtools: inspect and modify FAT boot partitions'
            'dosfstools: check FAT boot partitions'
            'openssh: create snapshots from a running device')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('d8e9e18e48a2124e5e367ffafb3313a3dcba7a8a8a8b162b1dcb8791964c6385')

build() {
    cd "$pkgname-$pkgver"
    export PKG_CONFIG_PATH=/usr/lib/openssl-3/pkgconfig
    export CGO_ENABLED=1
    export CGO_CPPFLAGS="$CPPFLAGS"
    export CGO_CFLAGS="$CFLAGS"
    export CGO_CXXFLAGS="$CXXFLAGS"
    export CGO_LDFLAGS="$LDFLAGS"
    export GOFLAGS="-buildmode=pie -trimpath -mod=vendor -modcacherw"
    go build -ldflags "-linkmode=external -X github.com/mendersoftware/mender-artifact/cli.Version=$pkgver" -o "$pkgname" .
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "$pkgname" "$pkgdir/usr/bin/$pkgname"
}
