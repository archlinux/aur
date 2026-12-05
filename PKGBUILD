# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=skaragianis
_gitname=lsty
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Terminal lists for Humans and Agents"

pkgver=0.12.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-musl' 'aarch64-unknown-linux-musl')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums=('fce4823f5205d29e350076f791d6ed950751883a129098a9704812990b82f143')
sha256sums_x86_64=('24e12fef1bb614588896af081796e05ce17fa6707ffca3d207ef4523b735be8f')
sha256sums_aarch64=('43c94e7df19988d66734370b357456e9ec395fcde6f0cde45b7ebcc5b889b3c0')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "../README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	install -Dm644 "THIRD-PARTY-LICENSES" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
