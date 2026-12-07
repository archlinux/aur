# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=navid-m
_gitname=hexal
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A modal text editor aiming to supersede Helix"

pkgver=0.3.7
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.zip::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.zip")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.zip::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.zip")
sha256sums=('2daddfda62230c7781dc88c1d0714435b6cc84d908683e9cf805a5cdd485b4b4'
            'ddec419b3e1e15ff0e03b24e51665e2be0a6b8c39cf5071d7e939ddc56370f4f')
sha256sums_x86_64=('e24e54d1fb8f1ee54c8b84001a4be9110dc061da88534b5fb255722c5d0bab21')
sha256sums_aarch64=('5ad5bc9de3db4ffc102ce8a78426fee42020f7acd45143d42bb19af99baf4313')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -dm755 "${pkgdir}/usr/share/${_appname}"
	cp -rfa "data" "${pkgdir}/usr/share/${_appname}/"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
