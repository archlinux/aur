# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=adriantaf
_gitname=clima
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="Native weather application for GNOME with data from Open-Meteo"

pkgver=0.1.0
pkgrel=1
_gitversion=${pkgver}

arch=('x86_64')
_barch=('amd64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0')

provides=("${_appname}")

depends=('glibc' 'libgcc' 'glib2' 'gtk4' 'dconf' 'cairo' 'libadwaita' 'libcrypto-awslc' 'hicolor-icon-theme')

options=('!strip')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/${pkgver}.tar.gz")
sha256sums=('db08f81bf96f730f3319be8c7799b552de1021600cb4ed96353dfd17c268302d')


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

	install -Dm755 target/release/${pkgname} "${pkgdir}/usr/bin/${pkgname}"

	install -Dm644 data/*.desktop -t "${pkgdir}/usr/share/applications/"

	install -dm755 ${pkgdir}/usr/share/icons/
	cp -rfa data/icons/hicolor "${pkgdir}/usr/share/icons/"

	install -Dm644 data/*.xml -t "${pkgdir}/usr/share/metainfo/"

	install -Dm644 data/schemas/*.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
