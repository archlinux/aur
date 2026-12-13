# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>


appauthor=yurijmikhalevich
appname=rclip

pkgname=${appname}-bin
pkgver=5.0.0
pkgrel=1
pkgdesc="AI-Powered Semantic Photo Search for the Command Line"

license=('MIT')

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

_url_github="https://github.com/${appauthor}/${appname}"
_url_github_raw="https://raw.githubusercontent.com/${appauthor}/${appname}/v${pkgver}"
url=${_url_github}

provides=("${pkgname}")

provides=("${appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libstdc++')

options=('!strip')

source=("README-${pkgver}.md::${_url_github_raw}/README.md")
source_x86_64=("${appname}-${arch[0]}-${pkgver}.tgz::${_url_github}/releases/download/v${pkgver}/${appname}-${_barch[0]}.tar.gz")
source_aarch64=("${appname}-${arch[1]}-${pkgver}.tgz::${_url_github}/releases/download/v${pkgver}/${appname}-${_barch[1]}.tar.gz")
sha256sums=('50e384ecf66c47489155429e25e522685d821989f5ca127a4e1361ac84106cfa')
sha256sums_x86_64=('c877ed42c748ca2ec9bad3ca5ad2d05e539cfbf90cbb4afd7134203cf8f0c195')
sha256sums_aarch64=('d4322c9fd30d7a04c0168c7c5893da1255fd13e8f163719663bfac09bcec3080')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${appname}-${_CARCH}/" || exit

	install -Dm755 "${appname}" "${pkgdir}/usr/bin/${appname}"

	install -Dm644 "../README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "THIRD_PARTY_NOTICES.txt" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.txt"
}
