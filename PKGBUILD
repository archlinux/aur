# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=karimz1
pkgname=dupster
pkgdesc="Fast duplicate file finder with interactive TUI"

pkgver=1.0.0
pkgrel=1
_pkgvername=v${pkgver}

license=('Apache-2.0')
arch=('any')

url="https://github.com/${pkgauthor}/${pkgname}"

provides=("${pkgname}")
conflicts=("python-${pkgname}")

makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer')
depends=('python' 'python-rich' 'python-textual' 'python-typer')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_pkgvername}.tar.gz")
sha256sums=('7695c885ec41972e6196ed19071f8bdd01f5428f6af0e0d07e59450c19442da1')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}/"

    python -m build --wheel --no-isolation
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}/"

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
