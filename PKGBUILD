# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=gruntwork-io
_gitname=git-xargs
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="git-xargs is a command-line tool (CLI) for making updates across multiple Github repositories with a single command."

pkgver=0.1.19
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'i686' 'aarch64')
_barch=('linux_amd64' 'linux_386' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('git')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE.txt")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[0]}")
source_i686=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[1]}")
source_aarch64=("${_appname}-${arch[2]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[2]}")
sha256sums=('0c4f27391688bb4ea7018c1acfc6920e4f794306050f4a96cdc23cf6f88be847'
            '5a0f7871ec1c34d4d90e2d1ab4d5dd55651f6318b2cb5650e1e0c4c5403ab447')
sha256sums_x86_64=('e026dcb972f8b8da041cc9c2a577257bf017fe611db650349a0e617d6491cabe')
sha256sums_i686=('a88e8a83b04ba01663606aef6d445226437f09da0897d67b6b46696703887ba7')
sha256sums_aarch64=('56c229f58ce1dc4ea1fb99583ceb575584d60dbfb1241878d9534606613533ad')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
