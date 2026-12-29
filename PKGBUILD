# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=vmargb
_gitname=parts-of-speech
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Record voice-overs with a studio-like review workflow"

pkgver=0.5.3
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('linux-x64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Unlincense')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'alsa-lib')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md" "LAUNCHER.desktop" "ICON.png")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
sha256sums=('2245f69b3059a674a981d59d44035104ae49759762debcbc6cc6432f882c23f8'
            'f67dd6a822120135c1d517531cc03947ee8b96f212dcda8067bd8664e3a2e1ce'
            '4762cf1d2e0985a18fcda771f54d3965c4814a851be22a674d2b649804ce0179')
sha256sums_x86_64=('4223322724a6bef8767b79d70319c80319c414b8ace68cf3f1ea223682cb65fd')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "LAUNCHER.desktop" "${pkgdir}/usr/share/applications/${_appname}.desktop"
	install -Dm644 "ICON.png" "${pkgdir}/usr/share/icons/${_appname}.png"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
