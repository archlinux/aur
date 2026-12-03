# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=karimz1
pkgname="dupster"
pkgdesc="Fast duplicate file finder with interactive TUI"

pkgver=0.2.0
pkgrel=2
_pkgvername=v${pkgver}-rc.${pkgrel}

license=('Apache-2.0')
arch=('any')

url="https://github.com/${pkgauthor}/${pkgname}"

provides=("${pkgname}")
conflicts=("python-${pkgname}")

makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer' 'python-hatchling')
depends=('python' 'python-rich' 'python-textual' 'python-typer')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${_pkgvername}.tar.gz")
sha256sums=('3d8fe0df99cb822016815336acf280b16db4b00edc43c5d34d7574610f844687')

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
