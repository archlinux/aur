# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=hcl-tools
pkgver=2.26.0
pkgrel=1
pkgdesc="Tools for parsing and formatting HCL based files (hcldec, hclfmt, hclspecsuite)"
arch=('x86_64' 'aarch64')
url="https://github.com/hashicorp/hcl"
license=('MPL-2.0')
depends=('glibc')
makedepends=('git' 'go')
source=("git+${url}.git#tag=v${pkgver}")
sha256sums=('a491ac5418a335b9cfa5ba6e68e5ffa6a4899e0e429b7e7be0ae18449941b44b')

build() {
    cd "${srcdir}/hcl"
    export CGO_CPPFLAGS="$CPPFLAGS"
    export CGO_CFLAGS="$CFLAGS"
    export CGO_CXXFLAGS="$CXXFLAGS"
    export CGO_LDFLAGS="$LDFLAGS"
    export GOPATH="${srcdir}"
    export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
    go build -ldflags "-compressdwarf=false -linkmode external" -o build/ ./cmd/...
}

package() {
    cd "${srcdir}/hcl"
    install -Dm755 -t "${pkgdir}/usr/bin/" ./build/{hcldec,hclfmt,hclspecsuite}
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
