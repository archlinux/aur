# Maintainer: William Varmus <0 at willvar dot tw>

pkgname=app-store-connect-cli
pkgver=7.27.0
pkgrel=1
pkgdesc='Unofficial command-line client for App Store Connect (built from source)'
arch=('x86_64')
url='https://github.com/rorkai/App-Store-Connect-CLI'
license=('MIT')
depends=('ca-certificates')
makedepends=('go>=1.27.5')
conflicts=('asc' 'asc-bin' 'asc-git' 'app-store-connect-cli-bin')
options=('!strip' '!debug')
_commit='780aae43fc8de8608b421efbb5dba013911cb1fb'
_commit_date='2027-01-01T13:54:34+09:00'
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('ee81850e91f2be5f1a9fd62983c93fa20433051608d137b1411a8fff6ad3bc5e')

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
