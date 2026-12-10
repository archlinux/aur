# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor=CadenFinley
_appname=CJsShell
_execname=cjsh
pkgname=${_execname}-bin
pkgdesc="POSIX shell scripting meets Modern Shell Features"

pkgver=2.0.2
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
sha256sums=('1b50b82098227c5ccbdc4e38aeadafd0e086797b53feb043fdf356efbf019695'
            '047b9969d882ea739574c6c144d9ecc4e8769a0a6c9ce749749e1e58552c5b11'
            '892d7ee677070c71d4d861f5e70a99183aad59b2598c55cbdbc032d0d507f0ce'
            '92e95eaf9b840d1ac77cec9f69d18ebb86a0c219248b46fc34f9a5878d2fd312'
            '4c86c528a619d6f7398753b287a0c7c9f2258b8b040d6a7ac01bb3be265f3c77'
            'ca221365ea43ba9e2469a93422067445ce8c9c82591c1d1fbc5134e12bbfed92')
sha256sums_x86_64=('14dff0c36741128fd53cce0ab5db9163f5c2f3398fc088a384f5492741f39ecc')
sha256sums_aarch64=('add973f4bb960655b86974154f69fd9dcf55e12806b1d2ce8a1c928400406afd')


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
