# Maintainer: M0N7Y5
# shellcheck shell=bash disable=SC2034,SC2154

pkgname=onedev-tod
_pkgname=tod
pkgver=4.6.1
pkgrel=1
_pkgsrc="${_pkgname}-${pkgver}"
pkgdesc='TheOneDev CLI: OneDev issues, pull requests, builds and CI/CD jobs against local changes'
arch=('x86_64' 'aarch64')
url='https://code.onedev.io/onedev/tod'
license=('MIT')
depends=('glibc')
makedepends=('go')
# tod-bin (Todoist CLI) provides 'tod' and also installs /usr/bin/tod.
conflicts=('tod')
# The GitHub mirror carries the release tags the updater tracks.
source=("${_pkgsrc}.tar.gz::https://github.com/theonedev/tod/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('f31d14e130c6a06e8ba0fec9629bdab99738b9d1cc737a45e7ae1bf88980c4bac9481400ebaaa059f0bd5c313013ea20ae0d8bc286c52e34269d0288634ac8f4')

prepare() {
  cd "${_pkgsrc}"
  export GOPATH="${srcdir}/gopath"
  go mod download -modcacherw
}

build() {
  cd "${_pkgsrc}"
  export GOPATH="${srcdir}/gopath"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o build/ .
}

check() {
  cd "${_pkgsrc}"
  export GOPATH="${srcdir}/gopath"
  go test ./...
}

package() {
  cd "${_pkgsrc}"
  install -Dm755 "build/${_pkgname}" -t "${pkgdir}/usr/bin"
  install -Dm644 readme.md cli.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 license.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
# vim:set ts=2 sw=2 et:
