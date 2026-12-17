# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=zeen-lang
_gitname=zeen
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Compiler, language server and package manager of the Zeen language"

pkgver=0.8.0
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
sha256sums_x86_64=('28a9063b1169d04d0feecc124754add0128e0e0d27e44993810f1b9ec07c9bfd')
sha256sums_aarch64=('49a0689408298b4aca9c4bc14637f0bb1dd973e42c02a3fb138aa92475d13c3c')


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
