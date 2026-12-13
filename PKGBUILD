# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>


appauthor=yurijmikhalevich
appname=rclip

pkgname=${appname}-bin
pkgver=5.0.1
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
sha256sums=('00f2024418aca3981ed02b1acb7a02fc934c177e79e8c00e77038ad7f4423634')
sha256sums_x86_64=('3245fff0ed45fa7702cec2e437eb8951d9d705d4e5edfb75abcdaa39f8189cbe')
sha256sums_aarch64=('518a667adb083235b6475a7382dfa9ca76e304ab310a25c306a45448a8ac286c')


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
