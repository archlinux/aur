# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=qtx-es
_gitname=brash
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A shell wrapper with an inline command bar, themes and configurable prompts. Wraps bash, zsh or fish."

pkgver=0.1.67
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
sha256sums=('da959e45f0ab5d5da2b694096ad4ad6d8e92758574bdde2992ea9868d7bd3dc3'
            'ece37c4e04218847b234d67ac3b306429420eae8aa56e4d9ac5cf257564f9d66')
sha256sums_x86_64=('7651f5d6b358848d46df4e75872b2c9f0cee7a09d88d29e8e1d3ab8a8f9293a6')
sha256sums_aarch64=('7a5e54fda557b66f775376c65cf44206f13b09f9902fc2d4a445437389b7f857')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "usr/bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "GUIDE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/GUIDE.md"
	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "usr/share/licenses/${_appname}/LICENSE-"* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
