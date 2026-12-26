# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor="workdone0"
pkgname="twig"
pkgver=3.3.0
pkgrel=1
pkgdesc="Inspect, navigate, and understand complex JSON files in your terminal"

license=('MIT')
arch=('any')

_url_github="https://github.com/${pkgauthor}/${pkgname}"
url="${_url_github}"

provides=("${pkgname}")

makedepends=('cargo')
depends=('glibc' 'libgcc')

source=("${pkgname}-${pkgver}.tar.gz::${_url_github}/archive/v${pkgver}.tar.gz")
sha256sums=('447f1f6edc2a3075b5647fc947682f4335670449c32b0ec1b59709fb250342f5')


prepare() {
	cd "${pkgname}-${pkgver}" || exit

	cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
	cd "${pkgname}-${pkgver}" || exit

	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

check() {
	cd "${pkgname}-${pkgver}" || exit

	export CARGO_TARGET_DIR=target
	cargo test --frozen --release
}

package() {
    cd "${pkgname}-${pkgver}" || exit

    install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
