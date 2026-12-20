# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>


appauthor=yurijmikhalevich
appname=rclip

pkgname=${appname}-bin
pkgver=5.1.0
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
sha256sums=('9cd6df3e6e412925479acb47a52e8789930af106cccc5df5f5b96d8e9a08060b')
sha256sums_x86_64=('f4598cb9ffa40997c1f63883fe72c085c3da73d1487d1f3cdb7df3434ab9644a')
sha256sums_aarch64=('3d56804980bf1ec9749a68a9055c84dfa95216a6977ab06ca49a6756cd9fd2d9')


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
