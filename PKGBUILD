# Maintainer: Olivier Eblé <olivier at eble dot fr>
# Contributor: Dimitris Kiziridis <ragouel at outlook dot com>

pkgname=immortal
pkgver=0.24.7
pkgrel=1
pkgdesc="A *nix cross-platform (OS agnostic) supervisor"
arch=('x86_64')
url='https://immortal.run'
license=('BSD-3-Clause')
depends=('glibc')
makedepends=('go')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/immortal/immortal/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('f4e646bda8ed8124271f002ceefea4949fcb8d70e2ec55856641b4be8cf69c51')

prepare() {
  cd "${pkgname}-${pkgver}"
  mkdir -p build
  export GOPATH="${srcdir}"
  go mod download -modcacherw
}

build() {
  cd "${pkgname}-${pkgver}"
  export GOPATH="${srcdir}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  go build -o build -ldflags "-linkmode=external -X main.version=${pkgver}" ./...
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 build/immortal build/immortalctl build/immortaldir -t "${pkgdir}/usr/bin/"
  install -Dm644 man/immortal.8 man/immortalctl.8 man/immortaldir.8 -t "${pkgdir}/usr/share/man/man8/"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
  install -dm755 "${pkgdir}/usr/share/doc/${pkgname}"
  cp -r example "${pkgdir}/usr/share/doc/${pkgname}/"
}
