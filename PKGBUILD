# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: João Vitor S. Anjos <jvanjos at protonmail dot com>

pkgauthor="royreznik"
pkgname="rexi"
pkgver=1.3.0
pkgrel=1
pkgdesc="Terminal UI for Regex Testing"

arch=('any')
license=('MIT')
url="https://github.com/${pkgauthor}/${pkgname}"

makedepends=('python-build' 'python-installer' 'python-wheel' 'python-poetry-core')
depends=('python' 'python-textual' 'python-colorama' 'python-typer')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('3a6863efb3f5b63423b32f6d04e6b9ebd73e5adfef1f6a971b27578775da28ee111fd90ccaac9c106c838431a3d0109a2b58d633fe187a3a89fd18d775a442d1')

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
