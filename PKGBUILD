# Maintainer: William Varmus <0 at willvar dot tw>

pkgname=app-store-connect-cli
pkgver=7.18.2
pkgrel=1
pkgdesc='Unofficial command-line client for App Store Connect (built from source)'
arch=('x86_64')
url='https://github.com/rorkai/App-Store-Connect-CLI'
license=('MIT')
depends=('ca-certificates')
makedepends=('go>=1.27.5')
conflicts=('asc' 'asc-bin' 'asc-git' 'app-store-connect-cli-bin')
options=('!strip' '!debug')
_commit='27526ecea0e1882c31227ae83215619a6bfdf914'
_commit_date='2026-12-13T22:02:13Z'
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('d5ccd2dc8ca43f03c70c5988dd381647de6dcadaaa9e316499dd57b20af3fa77')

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
