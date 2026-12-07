# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=smanookian
_gitname=calinator
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A modern terminal calendar with two-way sync (Google, iCloud, CalDAV)"

pkgver=0.2.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('x86_64-linux')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')
optdepends=('gnome-keyring: store account passwords and sign-ins (or any Secret Service keyring)'
            'mako: reminder notifications (or any notification daemon)')

install="${_appname}.install"

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
sha256sums_x86_64=('be6ba2fa6fdc38c66689d601c5e5af64662eeb8d6366af94ac4e09b5265f39b2')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" -t "${pkgdir}/usr/bin/"

	install -Dm644 "${_appname}.desktop" -t "${pkgdir}/usr/share/applications/"

	install -Dm644 "${_appname}.svg" -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
