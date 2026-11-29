# Maintainer: William Varmus <0 at willvar dot tw>

pkgname=app-store-connect-cli
pkgver=7.8.0
pkgrel=1
pkgdesc='Unofficial command-line client for App Store Connect (built from source)'
arch=('x86_64')
url='https://github.com/rorkai/App-Store-Connect-CLI'
license=('MIT')
depends=('ca-certificates')
makedepends=('go>=1.27.4')
conflicts=('asc' 'asc-bin' 'asc-git' 'app-store-connect-cli-bin')
options=('!strip' '!debug')
_commit='d8a7da9163c9fa36384a91fa863f93dd6f68ac23'
_commit_date='2026-11-28T15:38:19Z'
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('d092ea6bd1270c0bd3b3fec9853d2c415643ff656d950d66f72e03eface1e8ef')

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
