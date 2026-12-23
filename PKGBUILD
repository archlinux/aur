# Maintainer: Raphael Nestler (rnestler) <raphael.nestler@gmail.com>

pkgname=deploio-cli
pkgver=0.5.1
pkgrel=1
pkgdesc="A CLI for Deploio with simple commands and a dashboard."
arch=('x86_64')
url="https://github.com/renuo/deploio-cli"
license=('MIT')
optdepends=('rclone')
makedepends=('go')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${pkgver}.tar.gz")
sha256sums=('c72eba1d6e120c83a3d93a627477b32ba35cdb1e6b6d381c4809380dc2d302b9')

prepare() {
  cd "$pkgname-$pkgver"
  mkdir -p build/
}


build() {
  cd "$pkgname-$pkgver"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -ldflags "-s -w" -o build ./cmd/deploio
}


package() {
  cd "$pkgname-$pkgver"
  install -Dm755 build/deploio "$pkgdir"/usr/bin/deploio
}
