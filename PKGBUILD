# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor=CadenFinley
_appname=CJsShell
_execname=cjsh
pkgname=${_execname}-bin
pkgdesc="POSIX shell scripting meets Modern Shell Features"

pkgver=2.2.1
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
sha256sums=('944ea2d798134243e2a39b339b50bf4ce9f88abd8619edb964bb00a9ac72759c'
            '32e0ef63c747327a727e81fccddade646d370480911790a9c31ad816cba06642'
            '79088389a621ff2488797140dfebb484b2b7ec72f71553aa86654b647e333809'
            'f4eb38809cc200fa1903c605071bba80bed6d304eef5b870d3cf910bf82b93ba'
            '165bab6433a1176f9d236a633c00c76401c7246130f6bf7128d13851ea9f5629'
            '33ca840b1daae37afad660039f25f4889b1532548aeab9d2e6d6d26b9fbf423b')
sha256sums_x86_64=('a92da678bf1438c680ecff5d68702ee79f27153369b3507e8eb7186e4d9ec90e')
sha256sums_aarch64=('135ea78efba20e2e4a8a8cb04fb696388eb4840b88a78b3fa5e06b07d8dcd65b')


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
