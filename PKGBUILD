# Maintainer: nazze <nazze@localhost>

pkgname=mender-cli
pkgver=2.0.0
pkgrel=1
pkgdesc="Mender.io command-line client"
arch=('x86_64' 'aarch64')
url="https://github.com/mendersoftware/mender-cli"
license=('Apache-2.0')
depends=('ca-certificates')
makedepends=('go')
source=("$pkgname-$pkgver.tar.gz::https://github.com/mendersoftware/mender-cli/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1fda34045cdbe9914f04d7eaebc0933f7d14c2952dd9c149f278479cd47e37fc')

prepare() {
  cd "$pkgname-$pkgver"
  export GOPATH="${srcdir}"
  export GOFLAGS="-mod=readonly -modcacherw"
  go mod download
}

build() {
  cd "$pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOPATH="${srcdir}"
  export GOFLAGS="-mod=readonly -modcacherw -trimpath"
  go build -buildmode=pie -tags nopkcs11 \
    -ldflags "-s -w -X github.com/mendersoftware/mender-cli/cmd.Version=$pkgver" \
    -o mender-cli .
}

check() {
  cd "$pkgname-$pkgver"
  export GOPATH="${srcdir}"
  export GOFLAGS="-mod=readonly -modcacherw"
  go test -tags nopkcs11 ./...
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 mender-cli "$pkgdir/usr/bin/mender-cli"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
