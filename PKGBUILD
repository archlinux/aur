# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=karimz1
pkgname=dupster
pkgdesc="Fast duplicate file finder with interactive TUI"

pkgver=0.2.1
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
sha256sums=('ce7ce2f17705b7db1c7fa0cd5c65006eb698d48efb62ee0e330fbd8ebaf81000')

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
