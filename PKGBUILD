# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor=CadenFinley
_appname=CJsShell
_execname=cjsh
pkgname=${_execname}-bin
pkgdesc="POSIX shell scripting meets Modern Shell Features"

pkgver=2.0.1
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
sha256sums=('3a31beb8048011d995828824702a70f2f410ac6c2285ce8a29cd58ab611fd052'
            'c1f3f816bbc1be6d1d93c864454f731a071d125fa57cfcc419b91e7bab8b591a'
            '892d7ee677070c71d4d861f5e70a99183aad59b2598c55cbdbc032d0d507f0ce'
            'beb656ab37de54cb860f6550adb1420f9ac756cd0106e82b946e9f582ce547f4'
            '4c38cc4aa839122b6541ddd7462066e61d67672f9b2db3527977b3fb006850b0'
            '598e03cbdedf88c272877b8c5b852fcdf47d293958f8bc224010e14571766ac9')
sha256sums_x86_64=('7563959d27f140751849b5c1eb50d903e29e3f6e076f59ce168fbb20318559af')
sha256sums_aarch64=('45e11a1dc51edf985f14ceaee862ee55566c146864837a04efb54a6f8180b34c')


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
