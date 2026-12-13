# Maintainer: Josef Vybíhal <josef.vybihal@gmail.com>
# Contributor: Sebastiaan Tammer <sebastiaantammer at gmail dot com>
# Contributor: stocki <mail at firstname lastname dot de>
# Contributor: aimileus <me at aimileus dot nl>
# Contributor: zfo <zfoofz1@gmail.com>

pkgname=gcsfuse
pkgver=4.1.0
pkgrel=1
pkgdesc="A user-space file system for interacting with Google Cloud Storage"
url="https://github.com/GoogleCloudPlatform/gcsfuse"
arch=('x86_64')
license=('Apache-2.0')
depends=('glibc' 'fuse2')
makedepends=('go')
optdepends=('google-cloud-cli: authentication helper')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2601612034c72989c219cfafb1654c3e996e7b0ff03dec32e8258497d8539685')

prepare() {
    cd "$pkgname-$pkgver"
    mkdir -p build
    export GOPATH="$srcdir"
    go mod download -modcacherw
}

build() {
    cd "$pkgname-$pkgver"
    local _mod
    export GOPATH="$srcdir"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export CGO_ENABLED=1
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"

    _mod=$(go list -m)

    go build \
        -ldflags "-compressdwarf=false -linkmode=external -X $_mod/common.gcsfuseVersion=$pkgver" \
        -o build/gcsfuse \
        .

    go build \
        -ldflags "-compressdwarf=false -linkmode=external" \
        -o build/mount.gcsfuse \
        ./tools/mount_gcsfuse
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 build/gcsfuse "$pkgdir/usr/bin/gcsfuse"
    install -Dm755 build/mount.gcsfuse "$pkgdir/usr/bin/mount.gcsfuse"
    ln -s mount.gcsfuse "$pkgdir/usr/bin/mount.fuse.gcsfuse"
}
