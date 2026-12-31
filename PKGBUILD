# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: João Vitor S. Anjos <jvanjos at protonmail dot com>

pkgauthor="royreznik"
pkgname="rexi"
pkgver=1.3.1
pkgrel=1
pkgdesc="Terminal UI for Regex Testing"

arch=('any')
license=('MIT')
url="https://github.com/${pkgauthor}/${pkgname}"

makedepends=('python-build' 'python-installer' 'python-wheel' 'python-poetry-core')
depends=('python' 'python-textual' 'python-colorama' 'python-typer')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('02fa7281ecba45cfb91d02e193a5051bc97a1c8dcedd4fc773459f265c15e9884018b75cfb67a78fe85a5340ec72b9c87c1f3ebd384b64b0061582d4fb71fd6d')

build() {
	cd ${pkgname}-${pkgver}

	python -m build --wheel --no-isolation
}

package() {
	cd ${pkgname}-${pkgver}

	python -m installer --destdir="${pkgdir}" dist/*.whl

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
