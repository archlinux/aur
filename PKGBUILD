# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Amolith <amolith@secluded.site

_gitauthor=maaslalani
_gitname=invoice
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Command line invoice generator"

pkgver=0.1.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'i686' 'aarch64')
_barch=('linux_amd64' 'linux_386' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}_${pkgver}_${_barch[0]}.tar.gz")
source_i686=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}_${pkgver}_${_barch[1]}.tar.gz")
source_aarch64=("${_appname}-${arch[2]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}_${pkgver}_${_barch[2]}.tar.gz")
sha256sums=('88b5be084c57641d8b0efd5298c6b03dcfb9798e6489997d56e1cc665b4bd2d7'
            '7069df45685644321286444bcff25d322fbb10df4b9aa4de27f312f0a197bbf3')
sha256sums_x86_64=('e78a1e7b71d2562044b6e894ed67eeee2fa9bb299e0ec6bd11cb5e074bbe4728')
sha256sums_i686=('f97a9048ed07258915aea0a182b33759818c7718d433121ec76091ea77208488')
sha256sums_aarch64=('0e0e2f9afd61c1db6431178dfee3e039c385cf8a9fb4ed47c2df691280395b80')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
