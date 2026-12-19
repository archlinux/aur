# Maintainer: Rafael Baboni Dominiquini <rafaeldominiquini@gmail.com>

_pkgauthor=sigoden
_pkgname=projclean
pkgname=${_pkgname}-bin
pkgver=0.10.0
pkgrel=1
pkgdesc="Project dependencies & build artifacts cleanup tool"

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/v${pkgver}"

arch=('x86_64' 'i686' 'aarch64')
license=('MIT' 'Apache-2.0')

provides=("${_pkgname}")
conflicts=("${pkgname%-bin}")

depends=('curl' 'tar' 'gzip' 'unzip')
makedepends=('help2man')

source=("README_${pkgver}.md::${_urlraw}/README.md"
        "LICENSE-MIT_${pkgver}::${_urlraw}/LICENSE-MIT"
        "LICENSE-APACHE_${pkgver}::${_urlraw}/LICENSE-APACHE")
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-${arch[0]}-unknown-linux-musl.tar.gz")
source_i686=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-${arch[0]}-unknown-linux-musl.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-${arch[0]}-unknown-linux-musl.tar.gz")

sha256sums=('ef198f77bf6a2dbded09138c9b630a49e7da1bf5650ca3c7bbbe5588c3989ca6'
            '58b9882a15bfb5d12c6829b8376bc2b2e5dda05ce8e78c43b43f1c6213b53926'
            'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('976b8c3bbb131ea96c0ded349e21d9cc24f7421034bf6a9c0c86d1e15bb3430d')
sha256sums_i686=('976b8c3bbb131ea96c0ded349e21d9cc24f7421034bf6a9c0c86d1e15bb3430d')
sha256sums_aarch64=('976b8c3bbb131ea96c0ded349e21d9cc24f7421034bf6a9c0c86d1e15bb3430d')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

	install -Dm644 "README_${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-MIT_${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
	install -Dm644 "LICENSE-APACHE_${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}
