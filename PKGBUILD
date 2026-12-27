# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=xonoxc
_gitname=dient
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A terminal database client for MySQL, PostgreSQL, SQLite and Redis — with Vim-style keys."

pkgver=0.1.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md" "LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('145ab55b6469a349a05c5db9fdad83ce3d20f87aff614be57e03357c0712fa63'
            '1f739372522115a8374292761e5b506b593777f029c79c9e514c706a35afaad8')
sha256sums_x86_64=('9159bd6bd51d9cb52959f6729483e6b4aea8a2c79662ec00f025b99fdc7e171a')
sha256sums_aarch64=('881f2835d9a25da9c221c498679d11f24313fb20d291d1013158837dc44bcc79')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
