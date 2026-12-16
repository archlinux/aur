# Maintainer: William Varmus <0 at willvar dot tw>

pkgname=app-store-connect-cli
pkgver=7.19.2
pkgrel=1
pkgdesc='Unofficial command-line client for App Store Connect (built from source)'
arch=('x86_64')
url='https://github.com/rorkai/App-Store-Connect-CLI'
license=('MIT')
depends=('ca-certificates')
makedepends=('go>=1.27.5')
conflicts=('asc' 'asc-bin' 'asc-git' 'app-store-connect-cli-bin')
options=('!strip' '!debug')
_commit='c1bf93502df2267a40ee82d7fca9a62a7313fcaf'
_commit_date='2026-12-16T18:31:20Z'
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('01347615fcf20131e1446974e4cbbc304392e0450e3c62c4657164e1e6e9e31b')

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
