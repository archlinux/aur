# Maintainer: Radu Potop <radu@wooptoo.com>

pkgname=docker-credential-helpers
pkgver=0.9.14
pkgrel=1
pkgdesc='Credential helpers for Docker (pass and secretservice)'
arch=(x86_64)
url="https://github.com/docker/${pkgname}"
license=('MIT')
depends=('libsecret' 'pass')
makedepends=('go')
provides=(
    "docker-credential-pass=${pkgver}"
    "docker-credential-secretservice=${pkgver}"
)
conflicts=(
    'docker-credential-pass'
    'docker-credential-pass-bin'
    'docker-credential-secretservice'
    'docker-credential-secretservice-bin'
)
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('21c950f59d857354f64b72cd4f33686c9714f1b6a6574e4f65afaec1f8c7210a')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"

    GOFLAGS='-buildmode=pie -mod=vendor' \
        make CGO_CFLAGS="${CFLAGS}" \
        VERSION="v${pkgver}" REVISION=unknown \
        build-pass build-secretservice
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    install -D -m 0755 bin/build/docker-credential-pass "${pkgdir}/usr/bin/docker-credential-pass"
    install -D -m 0755 bin/build/docker-credential-secretservice "${pkgdir}/usr/bin/docker-credential-secretservice"
    install -D -m 0644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
