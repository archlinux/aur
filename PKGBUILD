# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=qtx-es
_gitname=brash
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A shell wrapper with an inline command bar, themes and configurable prompts. Wraps bash, zsh or fish."

pkgver=0.1.48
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
sha256sums=('1f6c7b26fedfc46d2edc830f5af47d310e3072b20c0d624e33bafda9304b41ea'
            '14ba6207a67e9733d2950fa5a0344f7d8383ae71c905f723362c4abb9d69f30c')
sha256sums_x86_64=('b2b0663fbc3eaaec3b0af5dffd81c11df878179fc4e1af44621a2186cca891cd')
sha256sums_aarch64=('76f64ed626674c09c9909a2e83192fdcc5f71782ea18a6123be12c3c225e249a')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "usr/bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "GUIDE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/GUIDE.md"
	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "usr/share/licenses/${_appname}/LICENSE-"* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
