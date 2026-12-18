# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=netflow2ng
pkgver=0.2.2
pkgrel=4
pkgdesc="NetFlow v9 collector for ntopng"
arch=('x86_64')
url="https://github.com/synfinatic/netflow2ng"
license=('MIT')
makedepends=('go' 'protoc-gen-go')
depends=('glibc' 'zeromq')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('009be49b8db23f39c21bd216c8ee1ddb317f6257478d0e9a5948aa0bd6229e6a')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	export CGO_CPPFLAGS="${CPPFLAGS}"
	export CGO_CFLAGS="${CFLAGS}"
	export CGO_CXXFLAGS="${CXXFLAGS}"
	export CGO_LDFLAGS="${LDFLAGS}"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
	make
}

package() {
	install -Dm 755 "${srcdir}/${pkgname}-${pkgver}/dist/netflow2ng-${pkgver}" "${pkgdir}/usr/bin/netflow2ng"
	install -Dm644 "${srcdir}/${pkgname}-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
