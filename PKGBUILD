# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_ghauthor=kooler
_ghname=MiddayCommander
_pkgname=midday-commander
_appname=mdc
pkgname=${_pkgname}-bin
pkgdesc="A TUI dual-panel terminal file manager written in Go, inspired by Midnight Commander."

pkgver=0.18
pkgrel=1
_ghversion=${pkgver}
_ghversionname=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_amd64' 'linux_arm64')

url="https://github.com/${_ghauthor}/${_ghname}"
_urlraw="https://raw.githubusercontent.com/${_ghauthor}/${_ghname}/${_ghversionname}"

license=('MIT')

makedepends=('git')
provides=("${_appname}")
conflicts=("${pkgname%-bin}")

source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.tgz::${url}/releases/download/${_ghversionname}/${_ghname}_${_ghversion}_${_barch[0]}.tar.gz")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}.tgz::${url}/releases/download/${_ghversionname}/${_ghname}_${_ghversion}_${_barch[1]}.tar.gz")
sha256sums_x86_64=('c6ef068caccd12816b674f5d1a98d5579df74999f5e8bd705410c7f7f5ae370b')
sha256sums_aarch64=('065f146d5c8f4879fc32d6949774841f8930d3690e043433a84b6ce677e55a1f')


prepare() {
	cd "${srcdir}/" || exit

	rm -rf git && git clone -n --depth=1 --filter=tree:0 "${url}" git && cd git

	git sparse-checkout set --no-cone config.example.toml /themes && git checkout
}

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "git/config.example.toml" -t "${pkgdir}/usr/share/doc/${pkgname}/config/"
	for theme in "git/themes/"*.toml; do
		install -Dm644 "${theme}" -t "${pkgdir}/usr/share/${_appname}/themes/"
	done

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
