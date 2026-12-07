# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=pickywawa
_gitname=cyberdog
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Modern SSH/SFTP manager: file explorer, terminal, server health dashboard and quick actions"

pkgver=2.2.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('linux-amd64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libstdc++' 'bash' 'gtk3' 'glib2' 'systemd-libs' 'nss' 'pango' 'libxext' 'dbus' 'mesa' 'alsa-lib' 'libxcb' 'libxrandr' 'libx11' 'libxfixes' 'libxdamage' 'libxkbcommon' 'libxcomposite' 'at-spi2-core' 'expat' 'cairo' 'nspr' 'libcups' 'hicolor-icon-theme')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.deb::${_ghurl}/releases/download/${_gitversion}/${_appname^}-${pkgver}-${_barch[0]}.deb")
sha256sums=('1fd3df204bf993712240df61c14bc437fe804ed0ba6a06feddb72aa4c2d63f66'
            '6fb2a4ba14ccdf8691158f5dae6eb13e4381be8070f2d78182efbd4239cc4f68')
sha256sums_x86_64=('9346cf88be4bd9b1188ebaf4bc3ca0efe65a273046e624433d06bfa35abace8d')


packageX() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

package() {
	cd "${pkgdir}"

	# this extracts all into the pkgdir
	tar -xf "${srcdir}/data.tar.xz" --exclude="usr/share/doc"

	install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
