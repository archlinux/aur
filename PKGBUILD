# lexim

# Maintainer: Soramane <soramane32 at gmail dot com>

pkgname='lexim-git'
pkgver=1.7.0.r31.gca378df
pkgrel=1
pkgdesc="An LSP for QML that doesn't suck, unlike qmlls"
arch=('x86_64' 'aarch64')
url="https://github.com/soramanew/lexim"
license=('MIT')
depends=('glibc')
makedepends=('go' 'git' 'gcc')
options=('!debug')
provides=('lexim')
conflicts=('lexim')
source=("${pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "${pkgname}"
    git describe --long --abbrev=7 --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
    cd "${pkgname}"
    export CGO_CFLAGS="${CFLAGS}" CGO_CPPFLAGS="${CPPFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    go build -ldflags="-linkmode=external -s -w -X main.version=v${pkgver}" -o lexim .
}

package() {
    cd "${pkgname}"
    install -Dm755 lexim "${pkgdir}/usr/bin/lexim"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
