# Maintainer: Matthew Sexton <matthew@asylumtech.com>
pkgname=tsui-git
pkgver=0.2.0.r10.g2018695
pkgrel=1
pkgdesc='An (experimental) elegant TUI for configuring tailscale (dev branch)'
url='https://github.com/neuralink/tsui'
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc' 'libx11')
makedepends=('git' 'go')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname%-git}"
  mkdir -p build
  export GOPATH="${srcdir}"
  go mod download -modcacherw
}

build() {
  cd "${pkgname%-git}"
  export GOPATH="${srcdir}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o build .
}

check() {
  cd "${pkgname%-git}"
  export GOPATH="${srcdir}"
  export GOFLAGS="-mod=readonly -modcacherw"
  go test ./...
}

package() {
  cd "${pkgname%-git}"
  install -Dm755 "build/${pkgname%-git}" "${pkgdir}/usr/bin/${pkgname%-git}"
  install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
