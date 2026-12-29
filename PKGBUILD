# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=webxsid
_gitname=crona
_appname=${_gitname}
_execname=(${_appname}{,-tui,-daemon})
pkgname=${_appname}-bin
pkgdesc="Local-first work tracking for people who live in the terminal"

pkgver=1.10.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-amd64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_execname[@]}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.zip::${_ghurl}/releases/download/${_gitversion}/${_appname}-bundle-${pkgver}-${_barch[0]}.zip")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.zip::${_ghurl}/releases/download/${_gitversion}/${_appname}-bundle-${pkgver}-${_barch[1]}.zip")
sha256sums_x86_64=('e73180a976918761346588459fb97c625d753ab20e953218f895ccae11b08fe5')
sha256sums_aarch64=('f67fa5f2043adbb443d88ac29ccf2cbe0c07327fb03081ba9ab2f8bd79061ca7')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_execname[@]}" -t "${pkgdir}/usr/bin/"

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
