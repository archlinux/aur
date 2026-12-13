# Contributor: S1LV3R <me@s1lv3r.codes>
# Maintainer: Matthew Sexton <matthew@asylumtech.com>
pkgname=tsui
pkgver=0.2.0
pkgrel=2
pkgdesc='An (experimental) elegant TUI for configuring tailscale'
url='https://github.com/neuralink/tsui'
source=("$pkgname-$pkgver.tar.gz::https://github.com/neuralink/tsui/archive/v$pkgver.tar.gz")
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc' 'libx11')
makedepends=('go')
sha256sums=('1ae87ad281587efbf80ef0bf9cc0b519dd4f08465cb378e34e97230f2f3526f0')

prepare() {
  cd "$pkgname-$pkgver"
  mkdir -p build
  export GOPATH="${srcdir}"
  go mod download -modcacherw
}

build() {
  cd "$pkgname-$pkgver"
  export GOPATH="${srcdir}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o build .
}

check() {
  cd "$pkgname-$pkgver"
  export GOPATH="${srcdir}"
  export GOFLAGS="-mod=readonly -modcacherw"
  go test ./...
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "build/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
