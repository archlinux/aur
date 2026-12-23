# Maintainer: agony <27015 at riseup dot net>

pkgname=keep-sorted-git
pkgver=r112.2073fa4
pkgrel=1
pkgdesc='Language-agnostic formatter that sorts lines between two markers in a larger file (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/google/keep-sorted'
license=('Apache-2.0')
depends=('glibc')
makedepends=('git' 'go')
provides=('keep-sorted')
conflicts=('keep-sorted')
source=("keep-sorted::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd keep-sorted
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd keep-sorted
  export GOPATH="${srcdir}/gopath"
  go mod download -x -modcacherw
}

build() {
  cd keep-sorted
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  go build -v -ldflags=-linkmode=external -o build/keep-sorted .
}

check() {
  cd keep-sorted
  export GOPATH="${srcdir}/gopath"
  export GOFLAGS='-buildvcs=false -mod=readonly -modcacherw'
  go test ./...
}

package() {
  cd keep-sorted
  install -Dm755 build/keep-sorted -t "${pkgdir}/usr/bin"
}
