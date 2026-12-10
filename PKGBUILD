# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=1broseidon
_gitname=cymbal
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Language-agnostic code navigation CLI powered by tree-sitter"

pkgver=0.19.0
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
sha256sums=('b0bc3cf2b4bc27da8a42cd37c97a8e4cd82327550defce5bd9e1ecda500fb36d'
            '8e65cefb5d48bee8c35a283c392b60f35ef1aea3dd55a1c9b8973baa2b15a96b')
sha256sums_x86_64=('6399624c516cf19b1eca2101e0eb5847eb9552babffad83e69aa895f7418f7f0')
sha256sums_aarch64=('d5ee124e37c90f8d83d6a56cee50c0da079991bd32d7b47286a08f3ee3bdf85a')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
