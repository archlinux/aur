# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=gossamer-lang
_gitname=gossamer
_appname=gos
pkgname=${_gitname}-bin
pkgdesc="The Gossamer programming language and tooling"

pkgver=0.94.10
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

makedepends=('git')
depends=('glibc' 'libgcc')

options=('!strip' 'staticlibs')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('52858c2872fd6c70b06a1d52a66760997bebb8a06fe4527449f8e801d6e84ab9')
sha256sums_aarch64=('ce9260226c874e99a61ed2c4d5712d496664e29d8877a34c705c533ef38f09d1')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

prepare() {
	cd "${srcdir}/" || exit

	rm -rf git && git clone -q -n --depth=1 --filter=tree:0 --branch "${_gitversion}" "${_ghurl}" git

	cd git && git sparse-checkout set --no-cone /examples /example-external-libraries && git checkout

	rm -rf examples/*.expected.txt examples/.gitignore* example-external-libraries/*.sh

	mv -f example-external-libraries examples/projects/external-libraries

	cp -rfa examples "${srcdir}/${_appname}-${pkgver}-${_CARCH}/"

	cd .. && rm -rf git
}

package() {
	cd "${srcdir}/${_appname}-${pkgver}-${_CARCH}/" || exit

	install -Dm755 ${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm644 lib${_gitname}*.a -t "$pkgdir/usr/lib/"

	install -dm755 "${pkgdir}/usr/share/${_gitname}/"
	cp -rfa examples "${pkgdir}/usr/share/${_gitname}/"

	install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
