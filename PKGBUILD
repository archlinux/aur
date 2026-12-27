# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=fjjjuv
_gitname=juv
_appname=${_gitname}
pkgname=${_gitname}-bin
pkgdesc="A universal programming language and toolchain"

pkgver=0.2.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

_pkgsrc="${_appname}-${pkgver}"

source_x86_64=("${_pkgsrc}-${arch[0]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_pkgsrc}-${_barch[0]}.tar.gz")
source_aarch64=("${_pkgsrc}-${arch[1]}.tgz::${_ghurl}/releases/download/${_gitversion}/${_pkgsrc}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('6807520381c0d834a904947b5e3c01a5dc52145723cdac58e6428969e4512322')
sha256sums_aarch64=('cc3b4795f213df3558500dddb42bca66a90701b8ba762862bed2c712c4dfd7f1')


prepare() {
	cd "${srcdir}/" || exit

	rm -rf git && git clone -q -n --depth=1 --filter=tree:0 --branch "${_gitversion}" "${_ghurl}" git

	cd git && git sparse-checkout set --no-cone /examples && git checkout

	cp -rfa examples "${srcdir}/" && cd .. && rm -rf git

	find examples/ -type f -name "README_FR.md" -delete
}

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -dm755 "${pkgdir}/usr/share/${_appname}/"
	cp -rfa examples "${pkgdir}/usr/share/${_appname}/"

	install -Dm644 "WIKI.md" "${pkgdir}/usr/share/doc/${pkgname}/WIKI.md"
	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
