# Maintainer:

pkgname=git-xargs
pkgver=0.1.19
pkgrel=1
pkgdesc="A command-line tool (CLI) for making updates across multiple Github repositories with a single command"
arch=('x86_64')
url="https://github.com/gruntwork-io/git-xargs"
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive//v${pkgver}.tar.gz")
b2sums=('ba2e9a80b56c21736ebbbc64e739e38cf664b7b80b546e5431bef835484de0ccc9ed8a1515d23dc45afa34d57d2e7c9da9e1d2896cdb832a65a95783256cb301')

build() {
    cd "${pkgname}-${pkgver}"
    mkdir -p build
}

build() {
    cd "${pkgname}-${pkgver}"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOPATH="${srcdir}"
    export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
    go build -o build/
}

package() {
    cd "${pkgname}-${pkgver}"
    install -Dm755 "build/${pkgname}" -t "${pkgdir}/usr/bin"
}
