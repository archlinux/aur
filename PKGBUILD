# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=0xcd21h
_gitname=borg-commander
_appname=(${_gitname%-commander}{,-relay})
pkgbase=${_gitname}-bin
pkgname=(${_gitname}-bin ${_gitname}-relay-bin)
pkgdesc="Midnight Commander + Yazi + Terminal multiplexer"

pkgver=0.12.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-musl' 'aarch64-unknown-linux-musl')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0' 'MIT')

conflicts=("${pkgname%-bin}")

options=('!strip')

source=("GUIDE-${pkgver}.md::${_ghurlraw}/docs/GUIDE.md")
source_x86_64=("${_appname[0]}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[0]}-${pkgver}-${_barch[0]}.tar.gz"
			   "${_appname[1]}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[1]}-${pkgver}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname[0]}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[0]}-${pkgver}-${_barch[1]}.tar.gz"
				"${_appname[1]}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname[1]}-${pkgver}-${_barch[1]}.tar.gz")
sha256sums=('31017e770113acb2d1a9373c5ac0eef5d0cccfa27f34eb687f98192b7f6ac3c0')
sha256sums_x86_64=('f772afaf378928283e82342b69f4cab9f8f58e266117edc4f93599e0bc498b75'
                   '7dfd3710ac138424719490750bc4bd3692cd2cadb32e5a1e9879ec1a2778454f')
sha256sums_aarch64=('85b1e144b1ad459717d201397c8538f9ed765b955745f98bc3dce68480889a9b'
                    'ca74e8c80de3420bf273a1fa32e2bcd186bb3db789d743790f25ac6fa10fefa0')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac


package_borg-commander-bin() {
	provides+=(${_appname[0]})

	cd "${srcdir}/${_appname[0]}-${pkgver}-${_CARCH}/" || exit

	install -Dm755 ${_appname[0]} -t "${pkgdir}/usr/bin/"

	install -Dm644 fonts/*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"

	install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
	install -Dm644 fonts/README.md "${pkgdir}/usr/share/doc/${pkgname}/FONTS.md"
	install -Dm644 ../GUIDE-${pkgver}.md "${pkgdir}/usr/share/doc/${pkgname}/GUIDE.md"

	install -Dm644 LICENSE-* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	install -Dm644 SYNTAX-LICENSES.md -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	install -Dm644 fonts/SymbolsNerdFont-LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

package_borg-commander-relay-bin() {
	provides+=(${_appname[1]})

	cd "${srcdir}/${_appname[1]}-${pkgver}-${_CARCH}/" || exit

	install -Dm755 ${_appname[1]} -t "${pkgdir}/usr/bin/"

	install -Dm644 LICENSE-* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
