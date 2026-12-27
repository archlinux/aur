# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor=CadenFinley
_appname=CJsShell
_execname=cjsh
pkgname=${_execname}-bin
pkgdesc="POSIX shell scripting meets Modern Shell Features"

pkgver=2.2.0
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

source=("LANGUAGE-COMPATIBILITY-${pkgver}.md::${_ghurlraw}/docs/src/reference/language-compatibility.md"
        "CONFIGURING-${pkgver}.md::${_ghurlraw}/docs/src/how-to/configuring.md"
        "SCRIPTING-${pkgver}.md::${_ghurlraw}/docs/src/how-to/scripting.md"
        "USING-${pkgver}.md::${_ghurlraw}/docs/src/how-to/using-cjsh.md"
        "EDITING-${pkgver}.md::${_ghurlraw}/docs/src/how-to/editing.md"
        "INSTALL-${pkgver}.md::${_ghurlraw}/docs/src/how-to/install.md")
source_x86_64=("${_execname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_appversion}/${_execname}-${_appversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_execname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_appversion}/${_execname}-${_appversion}-${_barch[1]}.tar.gz")
sha256sums=('9bb7fab3236b4615d0998118192baa2d883856a428fa3c6e2c321f603ebec06b'
            '2bb5e1a83a55aabda61dc18cef61e51447f084a4d54d83d05c5f95f3df4aa138'
            'c0bb8504b51415cb1ac1681454d90ccc71f78b1e610c39e0a6b3e7edc50c748e'
            '901915d375b6c31432793ad4fac8fdf5dd313cbdd4ab3f8e14d8ecb05ff82d38'
            '0c23af27b43bab6a931255105d69eb0b8a403b31047a5b1778394f700a0a66a9'
            'ccb0a75ea0e5a3b6144573847bf10366009633cd2f89fbe8649606ebdb8c73c6')
sha256sums_x86_64=('fea1dce3db75139a0e40b6876d735b14fa4bb2db510a72886ff82b33cf120c19')
sha256sums_aarch64=('909dd8b746a6aa8a9de97df8f4db514a4c21dfc9842ed34eb480766e1edc9792')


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

	install -Dm644 "${_execname}.1" "${pkgdir}/usr/share/man/man1/${_execname}.1"

	install -Dm644 "../LANGUAGE-COMPATIBILITY-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/LANGUAGE-COMPATIBILITY.md"
	install -Dm644 "../CONFIGURING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/CONFIGURING.md"
	install -Dm644 "../SCRIPTING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/SCRIPTING.md"
	install -Dm644 "../EDITING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/EDITING.md"
	install -Dm644 "../USING-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/USING.md"
	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "THIRD_PARTY_NOTICES" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES"
}
