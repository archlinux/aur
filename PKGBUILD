# lexim

# Maintainer: Soramane <soramane32 at gmail dot com>

pkgname='lexim-git'
pkgver=r85.ee012bd
pkgrel=1
pkgdesc="An LSP for QML that actually works, unlike qmlls"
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
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "${pkgname}"
    export CGO_CFLAGS="${CFLAGS}" CGO_CPPFLAGS="${CPPFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    local _version
    _version="$(git describe --tags --always --dirty 2>/dev/null || echo "dev")"
    go build -ldflags="-linkmode=external -s -w -X main.version=${_version}" -o lexim .
}

package() {
    cd "${pkgname}"
    install -Dm755 lexim "${pkgdir}/usr/bin/lexim"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
