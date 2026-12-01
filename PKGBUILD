# Maintainer: CosmicHeron <dev cosmicheron com>

_bin='ziso'
_pkgbase="${_bin}_compressor_rust"
pkgname="${_pkgbase}-bin"
pkgdesc='A rust written ziso compressor with multipple threads support'
url='https://github.com/Danixu/ziso_compressor_rust'
license=('Apache-2.0')
pkgver='1.0.3'
pkgrel='1'
arch=('x86_64')
provides=("$_bin")
conflict=("$_bin")
depends=('glibc' 'libgcc')
_src="${pkgname}-${pkgver}"
_license="LICENSE-${pkgver}"
source=(
	"${_src}.zip::${url}/releases/download/v${pkgver}/ziso-linux-x64-glibc.zip"
	"${_license}::https://raw.githubusercontent.com/Danixu/ziso_compressor_rust/refs/tags/v${pkgver}/LICENSE"
)
b2sums=('02c80cc5417c769b6ae894e704e75bb9cb1ff3ddefeb19fb0b863dfa375376cb0d1fb2e3919128f82f2a37db2e5ac368501a66f81566fc552833a68fff14abd0'
	'7e49a6bd1b1d8756ff8516fa4c7ec9503cfc2955ae12f53ded3332e82e5b2cef1bae036578a020f493ab642029424938cc6a5435cb2ee07c5d3c717e396e40ef')

package() {
	cd "${srcdir}" || exit
	install -Dm755 "${_bin}" "${pkgdir}/usr/bin/${_bin}"
	install -Dm644 "${_license}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
