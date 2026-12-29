# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Corey Kaylor <corey@kaylors.net>

_gitauthor=CoreyKaylor
_gitname=diffbandit
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Interactive terminal diff, 3-way merge, and Git/Jujutsu/Mercurial workbench"

pkgver=0.3.0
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

depends=('glibc' 'libgcc')
optdepends=(
	'git: Git repository integration'
	'jujutsu: Jujutsu (jj) repository integration'
	'mercurial: Mercurial (hg) repository integration'
	'github-cli: GitHub PR browser and review mode'
)

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('455efd5de792bab04e888dca768be59942e635e418d53adf03c62c355d75b738')
sha256sums_aarch64=('c3a799eaacfe82dd0ab2f58aaa82cf3d47728e586ef542d3389d60399b2c87e0')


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

	install -Dm755 "${_appname}" -t "${pkgdir}/usr/bin/"

	install -Dm755 "lib${_appname}_ffi.so" -t "${pkgdir}/usr/lib/"
	install -Dm644 "include/${_appname}.h" -t "${pkgdir}/usr/include/"

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
