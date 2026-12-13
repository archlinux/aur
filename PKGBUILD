# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

appauthor=yurijmikhalevich
appname=rclip

pkgname=${appname}
pkgver=5.0.0
pkgrel=1
pkgdesc="AI-Powered Semantic Photo Search for the Command Line"

license=('MIT')
arch=('x86_64' 'aarch64')

_url_github="https://github.com/${appauthor}/${appname}"
url=${_url_github}

provides=("${appname}")

makedepends=('cargo')
depends=('glibc' 'libgcc')

options=('!lto' '!strip')

source=("${pkgname}-${pkgver}.tgz::${_url_github}/archive/v${pkgver}.tar.gz")
sha256sums=('e71445fd94a348882a4ecc61a1b811272232e91af2ba6f9d58621d3de5886e66')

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
