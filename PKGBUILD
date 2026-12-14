# Maintainer: skedaddle <skedaddle@disroot.org>

pkgname=csvlint
pkgver=0.3.0
pkgrel=1
pkgdesc='A command-line utility for linting CSV files.'
arch=(x86_64)
url='https://github.com/Clever/csvlint'
license=(Apache-2.0)
makedepends=(
  git
  go
)
source=(
  "git+$url.git#tag=v$pkgver"
)
sha512sums=('e29dd89d0c911ad766f9e12467a893534addbdfeae57d4e72a80e4ba8e46537b855f40ebad717a8223e95b947f44a67e2959dad8bed3781134adbec7ec470cce')
b2sums=('047ef3d4e2b807a024607b7d97803976848cd234e7388a3c39fef9318b68bc2b55ceaa1c1276e4e34f8c0f28b65f1a516d54d55a2c71b7fe6a85a5b5b6b0262f')

prepare() {
  cd $pkgname
  GOFLAGS="-mod=readonly" go mod vendor -v
}

build() {
  cd $pkgname
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS="-buildmode=pie -mod=vendor -modcacherw"
  export GOPATH="$srcdir"

  go build -v -ldflags='-linkmode=external' ./cmd/csvlint
}

check() {
  cd $pkgname
  go test
}

package() {
  cd $pkgname
  install -vDm755 -t "$pkgdir/usr/bin" csvlint
}
