# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=aditya-sutar-45
_gitname=shellpdf
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="A simple pdf viewer for the terminal"

pkgver=0.1.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

makedepends=('make' 'pkg-config' 'gcc' 'ncurses' 'libpdfium')
depends=('glibc' 'ncurses' 'libpdfium')

options=('!strip')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('99cb509deec53d01f78f21a6a869f74456e6a440d380b824e0c373c96fc8c1ad')


prepare() {
	cd "${srcdir}/${_appname}-${pkgver}/"

	sed -i \
		-e 's|-I\$(PDFIUM_DIR)/include |-I$(PDFIUM_DIR)/include/pdfium |g' \
		-e 's|\$(wildcard \$(PDFIUM_DIR)/include/\*\.h)|\$(wildcard \$(PDFIUM_DIR)/include/pdfium/*.h)|g' \
		"Makefile"

	rm -rf "third_party/pdfium"
}

build() {
	cd "${srcdir}/${_appname}-${pkgver}/"

	make PDFIUM_DIR="/usr" build
}

check() {
	cd "${srcdir}/${_appname}-${pkgver}/"

	make PDFIUM_DIR="/usr" test
}

package() {
	cd "${srcdir}/${_appname}-${pkgver}/"

	install -Dm755 "bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
