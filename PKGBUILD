# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=lexiforest
_gitname=brimp
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Scalable browser runtime for agents"

pkgver=0.1.3
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libstdc++')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums=('536b66e2fa513fc00401ac56c38c20fdb03189fc80bc7dc292a64246d0c77e7b')
sha256sums_x86_64=('7d2b2fcbff44cf8fd087f3dfa8c4fe0e3e51ed912ffe0b32375946551187b391')
sha256sums_aarch64=('fd137b6117df9027a9221ec8d8b15de886c09dcb2061912de42901294994dc4f')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

_install_dir="/opt/${_appname}"

package() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit


	install -Dm755 ${_appname} -t "${pkgdir}/${_install_dir}/"

	install -Dm755 native/lib*so.* -t "${pkgdir}/${_install_dir}/native/"

	install -dm755 "${pkgdir}/usr/bin"
	ln -sf "${_install_dir}/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

	install -Dm644 "../README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
