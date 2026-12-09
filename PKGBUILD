# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=1broseidon
_gitname=cymbal
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Language-agnostic code navigation CLI powered by tree-sitter"

pkgver=0.18.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_x86_64' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${_gitversion}_${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${_gitversion}_${_barch[1]}.tar.gz")
sha256sums=('f33a7aa5a72ccc5e8c587f4a0912d033a3fd63a858f7c76592a417523e46b6de'
            '8e65cefb5d48bee8c35a283c392b60f35ef1aea3dd55a1c9b8973baa2b15a96b')
sha256sums_x86_64=('689fcddd7d490f574f8b2389251993f71939fdbac6894b95423df0ffe326f1be')
sha256sums_aarch64=('c83afab8e93677cffb2ef9f0fbea25b6ae8daa3775c94eb50627cee275586f2c')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
