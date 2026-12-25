# Maintainer: Julien Nicoulaud <julien.nicoulaud@gmail.com>

pkgname=shellclear
pkgver=0.3.4
pkgrel=1
pkgdesc='Find secrets in shell history and mask or remove them'
arch=('x86_64' 'aarch64')
url='https://github.com/devops247-online/shellclear'
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('74c35fa652e15311035c21554b096c32d216790a39344074fa892d1d13c04462')

prepare() {
  cd "${pkgname}-${pkgver}"

  export GOPATH="${srcdir}/gopath"
  go mod download -modcacherw
  go mod verify
}

build() {
  cd "${pkgname}-${pkgver}"

  export GOPATH="${srcdir}/gopath"
  export CGO_ENABLED=1
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  go build \
    -buildmode=pie \
    -trimpath \
    -mod=readonly \
    -modcacherw \
    -ldflags "-linkmode=external -X main.version=${pkgver} -X main.commit=archlinux" \
    -o "${pkgname}" \
    ./cmd/shellclear
}

check() {
  cd "${pkgname}-${pkgver}"

  export GOPATH="${srcdir}/gopath"
  # Keep the tests away from the real home directory and its history files.
  HOME="$(mktemp -d -p "${srcdir}")" HISTFILE= \
    GOCACHE="${srcdir}/gocache" \
    go test -mod=readonly -modcacherw ./...
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  # Apache-2.0 requires the NOTICE file to be redistributed.
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 README.md docs/DESIGN.md -t "${pkgdir}/usr/share/doc/${pkgname}"
}

# vim: ts=2 sw=2 et:
