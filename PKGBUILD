# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=qtx-es
_gitname=brash
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A shell wrapper with an inline command bar, themes and configurable prompts. Wraps bash, zsh or fish."

pkgver=0.1.50
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0' 'MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md" "GUIDE-${pkgver}.md::${_ghurlraw}/GUIDE.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tzst::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${pkgrel}-${arch[0]}.pkg.tar.zst")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tzst::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${pkgrel}-${arch[1]}.pkg.tar.zst")
sha256sums=('1f6c7b26fedfc46d2edc830f5af47d310e3072b20c0d624e33bafda9304b41ea'
            '04ecebf0fbcc036d47a6885d8a00c16adaaa51183dffc2b82a4247a49b87ea86')
sha256sums_x86_64=('1465a9f3fbfa68175ed635599e2d50e3420e373769412ae8f892af8ab7f554eb')
sha256sums_aarch64=('a964eab058c12f7a74dc2037a20943fa4b169e20b64321d9d98c8e314c26aaa8')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "usr/bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "GUIDE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/GUIDE.md"
	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "usr/share/licenses/${_appname}/LICENSE-"* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
