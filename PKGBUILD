# Maintainer: William Varmus <0 at willvar dot tw>

pkgname=app-store-connect-cli
pkgver=7.18.3
pkgrel=1
pkgdesc='Unofficial command-line client for App Store Connect (built from source)'
arch=('x86_64')
url='https://github.com/rorkai/App-Store-Connect-CLI'
license=('MIT')
depends=('ca-certificates')
makedepends=('go>=1.27.5')
conflicts=('asc' 'asc-bin' 'asc-git' 'app-store-connect-cli-bin')
options=('!strip' '!debug')
_commit='d9c42327bf2256011aa9f1615a4a8e3883ff0a7c'
_commit_date='2026-12-15T12:14:12Z'
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('0a8451c13b794199a1337152ca8a69f1d0e14e279ca94bdaa2625e62d4fc816f')

prepare() {
  cd "${srcdir}/App-Store-Connect-CLI-${_commit}"
  GOTOOLCHAIN=local GOMODCACHE="${srcdir}/go-mod" GOFLAGS='-modcacherw' go mod download all
}

build() {
  cd "${srcdir}/App-Store-Connect-CLI-${_commit}"
  export GOTOOLCHAIN=local GOMODCACHE="${srcdir}/go-mod" GOPROXY=off CGO_ENABLED=0
  go build -trimpath -buildvcs=false -mod=readonly \
    -ldflags "-s -w -X main.version=${pkgver} -X main.commit=${_commit:0:7} -X main.date=${_commit_date}" \
    -o asc .
}

package() {
  cd "${srcdir}/App-Store-Connect-CLI-${_commit}"
  install -Dm755 asc "${pkgdir}/usr/bin/asc"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
