# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=karimz1
pkgname="dupster"
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast duplicate file finder with interactive TUI"

license=('Apache-2.0')
arch=('any')

url="https://github.com/${pkgauthor}/${pkgname}"

provides=("${pkgname}")
conflicts=("python-${pkgname}")

makedepends=('python-setuptools' 'python-wheel' 'python-build' 'python-installer' 'python-hatchling')
depends=('python' 'python-rich' 'python-textual' 'python-typer')

source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('c4e6746b712ce8e76dcb711beeed85e41cdeffa0cdee41bd61c27e0a4d95ffbc')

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
