# Maintainer: Frederik Schwan <freswa at archlinux dot org>

pkgname=nameinator
_pkgname=NAMEinator
pkgver=0.1.0
pkgrel=1
pkgdesc='Open-source DNS benchmark utility - successor of namebench'
arch=('x86_64')
url='https://github.com/mwiora/NAMEinator'
license=('Apache')
depends=('bind-tools')
makedepends=('go' 'git')
source=("https://github.com/mwiora/NAMEinator/archive/v${pkgver}/NAMEinator-${pkgver}.tar.gz")
b2sums=('153993ef85daa3a565c44e8f8042a91d5a0335d0db1c55235a2d8021cbd1c3340e1e87e6aa50a6498f1ff9eef7ae8884818ebd4d387887d89d84189e3b63fab8')

build() {
  cd ${_pkgname}-${pkgver}
  export CGO_LDFLAGS="${LDFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build .
}

package() {
  cd ${_pkgname}-${pkgver}
  install -dm755 "${pkgdir}"/usr/lib/${pkgname} "${pkgdir}"/usr/bin/
  install -Dm755 ${_pkgname} "${pkgdir}"/usr/lib/${pkgname}/${pkgname}
  cp -ar datasrc "${pkgdir}"/usr/lib/${pkgname}/

  ln -s /usr/lib/${pkgname}/${pkgname} "${pkgdir}"/usr/bin/${pkgname}
}
