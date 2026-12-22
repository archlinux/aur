# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=qtx-es
_gitname=brash
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A shell wrapper with an inline command bar, themes and configurable prompts. Wraps bash, zsh or fish."

pkgver=0.1.60
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0' 'MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md" "GUIDE-${pkgver}.md::${_ghurlraw}/GUIDE.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tzst::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${pkgrel}-${arch[0]}.pkg.tar.zst")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tzst::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${pkgrel}-${arch[1]}.pkg.tar.zst")
sha256sums=('8dd0d077cdbad0f1d671a58b6d0589e8dfa89fd7016fd6e4939956d0b44050ca'
            '2049d3c16b184fc2461d19ce779a438730cd2926259787a50876a11a6f9e0e6b')
sha256sums_x86_64=('679d911d04ca26ba3f47ea2d922dcbd8709235bfa9a4192b5ce29b2cab6503f2')
sha256sums_aarch64=('319f50ba7a2169429ea48f467cd1a781378e6d6d1724609e68db7afe77d735c3')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "usr/bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "GUIDE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/GUIDE.md"
	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "usr/share/licenses/${_appname}/LICENSE-"* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
