# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>


appauthor=yurijmikhalevich
appname=rclip

pkgname=${appname}-bin
pkgver=5.0.2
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
sha256sums=('5115b4f983798c4a8c29b288ed877a54b7bb37a4f038718305fa0508b779ccea')
sha256sums_x86_64=('10e7bc80884c51c33905b9a9394ec063279181b7b241b72e61d023d84f316806')
sha256sums_aarch64=('108bf84ae1a147054608ccf82ede2b519e2b00163315d13c5506db8a340f8a03')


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
