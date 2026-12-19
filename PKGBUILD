# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=zeen-lang
_gitname=zeen
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Compiler, language server and package manager of the Zeen language"

pkgver=0.8.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64-gnu' 'linux-aarch64-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libstdc++' 'llvm-libs' 'zstd' 'zlib')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('4f0fefd9fccc50caccae9c97e66e359d0619fd61c556b2bd9e9fa055f6b0d07d')
sha256sums_aarch64=('81ae089804fa7b3ccee9ccb36d4bfb3d9112c695da33d063f36bbc75836c19e5')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_appname}-${pkgver}-${_barch[0]}/" || exit

	install -dm755 "${pkgdir}/usr/"{bin,share}

	cp -rfa bin/* "${pkgdir}/usr/bin/"
	cp -rfa share/* "${pkgdir}/usr/share/"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
