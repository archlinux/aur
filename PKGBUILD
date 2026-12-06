# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=pickywawa
_gitname=cyberdog
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Modern SSH/SFTP manager: file explorer, terminal, server health dashboard and quick actions"

pkgver=1.21.2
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
sha256sums=('14fe48f9262a1c9837102fa83abb75cf7fb01e7df1e79f0a18ae8badd50b328e'
            '6fb2a4ba14ccdf8691158f5dae6eb13e4381be8070f2d78182efbd4239cc4f68')
sha256sums_x86_64=('e3b79e64b466c6429293ee5cae1d1c03c60540cc106207dfb17253e73dfb1f1d')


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
