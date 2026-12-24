# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>


appauthor=yurijmikhalevich
appname=rclip

pkgname=${appname}-bin
pkgver=5.1.6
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
sha256sums=('2ed8fbdcf465adfb6486807f1516b98fe740542fa8ff4210b44e4f50e48ffcf2')
sha256sums_x86_64=('effb9f609c1e95edd231b792741a8cf502ad69daf6d9bb18aa1ff321f76c6351')
sha256sums_aarch64=('552b73a36982822fc377e0c7d9296e170556e0463136c15392fb9176ff3e8cdc')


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
