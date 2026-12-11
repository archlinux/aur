# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=stefanlogue
_pkgname=meteor
pkgname=${_pkgname}-bin
pkgver=0.33.0
_pkgvername=v${pkgver}
pkgrel=1
pkgdesc="A highly configurable CLI tool for writing conventional commits"
arch=('x86_64' 'i686' 'aarch64')
_barch=('amd64' '386' 'arm64')
url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"
license=('MIT')

provides=("${_pkgname}")
conflicts=("${_pkgname}")

source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.tar.gz::${url}/releases/download/${_pkgvername}/${_pkgname}-linux-${_barch[0]}.zip")
source_i686=("${_pkgname}-${arch[1]}-${pkgver}.tar.gz::${url}/releases/download/${_pkgvername}/${_pkgname}-linux-${_barch[1]}.zip")
source_aarch64=("${_pkgname}-${arch[2]}-${pkgver}.tar.gz::${url}/releases/download/${_pkgvername}/${_pkgname}-linux-${_barch[2]}.zip")
sha256sums_x86_64=('666f4bf49e2d092f9f0dbb277fd28037129aacdbcd087d3151f4a6def5ccb623')
sha256sums_i686=('6017739048b28531e721c4764568dd57d24bfc28c49b70c829d5e652b5836449')
sha256sums_aarch64=('ea864b5274b8d8257e1eeb2c15c88d45f2fb4e6becddb68b68fded9b8b02ea6d')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
