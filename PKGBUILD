# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=dividebysandwich
_gitname=rat-commander
_appname=rc
_aliasname=${_appname}edit
pkgname=${_gitname}-bin
pkgdesc="A self-contained 2-panel terminal file manager with modern amenities like truecolor support and many built-in system tools for viewing images, managing disks, networks and synchronizing and editing files"

pkgver=1.10.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-2.0')

provides=("${_appname}" "${_aliasname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libstdc++' 'alsa-lib' 'xz')

options=('!strip')

source=("LICENSE-${pkgver}::${_ghurlraw}/LICENSE"
		"${_appname}-${pkgver}.sh::${_ghurlraw}/packaging/shell/${_appname}.sh")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[1]}.tar.gz")
sha256sums=('8177f97513213526df2cf6184d8ff986c675afb514d4e68a404010521b880643'
            '414031b5f9e01892b2ceb58fae68b9670966f50ae0ee66c330258cb608cd1280')
sha256sums_x86_64=('9d81f9cc7ecebf7dac143ccf57c189fcd67d44d06bc737c2a7a5d70a52cbaad0')
sha256sums_aarch64=('7fb5b534f2c0581728c273c82b8a7a615af2f5da9bf28c10589cbf5d481b8551')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"
	ln -sf "/usr/bin/${_appname}" "${pkgdir}/usr/bin/${_aliasname}"

	install -Dm644 "${_appname}-${pkgver}.sh" "${pkgdir}/usr/share/${pkgname%-bin}/${_appname}.sh"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
