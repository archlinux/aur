# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor=CadenFinley
_appname=CJsShell
_execname=cjsh
pkgname=${_execname}-bin
pkgdesc="POSIX shell scripting meets Modern Shell Features"

pkgver=2.0.0
pkgrel=1
_appversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-gnu-x86_64' 'linux-gnu-arm64')

_ghurl="https://github.com/${_appauthor}/${_appname}"
_ghurlraw="https://raw.githubusercontent.com/${_appauthor}/${_appname}/${_appversion}"
url=${_ghurl}

license=('MIT')

provides=("${_execname}")
conflicts=("${pkgname%-bin}")
depends=('glibc' 'libgcc' 'libstdc++')

options=('!strip')

install="${_execname}.install"

source=("LANGUAGE-COMPATIBILITY-${pkgver}.md::${_ghurlraw}/docs/reference/language-compatibility.md"
        "CONFIGURING-${pkgver}.md::${_ghurlraw}/docs/how-to/configuring.md"
        "SCRIPTING-${pkgver}.md::${_ghurlraw}/docs/how-to/scripting.md"
        "USING-${pkgver}.md::${_ghurlraw}/docs/how-to/using-cjsh.md"
        "EDITING-${pkgver}.md::${_ghurlraw}/docs/how-to/editing.md"
        "INSTALL-${pkgver}.md::${_ghurlraw}/docs/how-to/install.md")
source_x86_64=("${_execname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_appversion}/${_execname}-${_appversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_execname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_appversion}/${_execname}-${_appversion}-${_barch[1]}.tar.gz")
sha256sums=('eb95410c8c674285312e860488ce854ab297d94adf59e8134ba1d059ed3dc1af'
            '36c2f00c57c8fa26e4f879253d4feb86db07acb076bc2dd82c00490184decb74'
            '892d7ee677070c71d4d861f5e70a99183aad59b2598c55cbdbc032d0d507f0ce'
            '7fe3100b7868f5f07fd67119f1a204333a32901890aab55ae05b0db9161a8af2'
            '7d114280bdd25a2e5498bcb29dd038467a36d916741f85f605cdcf171975b6ee'
            '598e03cbdedf88c272877b8c5b852fcdf47d293958f8bc224010e14571766ac9')
sha256sums_x86_64=('e7ca19663a5e051454b467793cd40a50b7e03023036bb64ee4e0f5e9e194bfe1')
sha256sums_aarch64=('9e19899d69bf580cb90d4f5c8e9fa379e3403667ecf5966af232aa0cee6e6002')


case ${CARCH} in
  ${arch[0]})
    _CARCH=${_barch[0]}
    ;;

  ${arch[1]})
    _CARCH=${_barch[1]}
    ;;
esac

package() {
	cd "${srcdir}/${_execname}-${_appversion}-${_CARCH}/" || exit

	install -Dm755 "${_execname}" "${pkgdir}/usr/bin/${_execname}"

	install -Dm644 "../LANGUAGE-COMPATIBILITY-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/LANGUAGE-COMPATIBILITY.md"
	install -Dm644 "../CONFIGURING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CONFIGURING.md"
	install -Dm644 "../SCRIPTING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/SCRIPTING.md"
	install -Dm644 "../EDITING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/EDITING.md"
	install -Dm644 "../USING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/USING.md"
	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "THIRD_PARTY_NOTICES" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES"
}
