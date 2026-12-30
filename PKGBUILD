# Maintainer: zoorat <zoorat [at] protonmail [dot] com>
# Contributor: Original submitter's  Dimitris Kiziridis <ragouel at outlook dot com>

_pkgname="opencomic"
pkgname="$_pkgname-bin"
pkgver=2.0.2
pkgrel=1

pkgdesc="Comic and Manga reader, written with Node.js and using Electron."
arch=('x86_64')
url="https://github.com/ollm/OpenComic"
license=('GPL3')

depends=("alsa-lib"
	"at-spi2-core"
	"cairo"
	"dbus"
	"expat"
	"gcc-libs"
	"gdk-pixbuf2"
	"glib2"
	"glibc"
	"gtk3"
	"hicolor-icon-theme"
	"libcups"
	"libdrm"
	"libx11"
	"libxcb"
	"libxcomposite"
	"libxdamage"
	"libxext"
	"libxfixes"
	"libxkbcommon"
	"libxrandr"
	"mesa"
	"nodejs"
	"nspr"
	"nss"
	"pango"
	"sh")
provides=("$_pkgname")
conflicts=("$_pkgname")
# replaces=("$_pkgname")
changelog="changelog.md"

source=("opencomic_${pkgver}_amd64.deb::https://github.com/ollm/OpenComic/releases/download/v${pkgver}/opencomic_${pkgver}_amd64.deb"
	"https://raw.githubusercontent.com/ollm/OpenComic/master/LICENSE")
b2sums=('e01182caa16d40afcb3061208ce6078b727c599907a1e5bd6890aff90226ec3a0061bf2a20e9ee0994c4590678de1406826d7c4b1ca12cb849ab0dd0217ac111'
	'399283bc59e70998486f2ae7b0af9f2f241206dd660e50808be3cef500adef2a9e8d449304f506d93bd2281e6b0729b16145173591deeb105ef545b769453e10')

noextract=("opencomic_${pkgver}_amd64.deb")

prepare() {
	(
		set -o pipefail
		bsdtar -xOf "opencomic_${pkgver}_amd64.deb" data.tar.xz | bsdtar -xf -
	)
	sed -i "s|Exec=/opt/OpenComic/opencomic|Exec=/usr/bin/${_pkgname}|" usr/share/applications/org.opencomic.app.desktop
}

package() {
	install -dm 755 "${pkgdir}/usr/share" "${pkgdir}/opt/${pkgname}" "${pkgdir}/usr/bin"
	cp -a usr/share/. "${pkgdir}/usr/share/"
	cp -a opt/OpenComic/. "${pkgdir}/opt/${pkgname}/"
	ln -s "/opt/${pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
	install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
