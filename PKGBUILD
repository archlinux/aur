# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=1broseidon
_gitname=cymbal
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Language-agnostic code navigation CLI powered by tree-sitter"

pkgver=0.18.0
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
sha256sums=('f39a35e5211eb3bd9230c01f90627b66df69b567413c3bc00a7e9db4eb586af3'
            '8e65cefb5d48bee8c35a283c392b60f35ef1aea3dd55a1c9b8973baa2b15a96b')
sha256sums_x86_64=('c6ff8cd58d737e004360a0d1c26d72c6bedf139c7d4602c1f0db585e783ed11d')
sha256sums_aarch64=('f9026a946006594f6502275ab3a20ae47e36092f14c48d4cfb2639c18187fea3')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
