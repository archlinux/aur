# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: morguldir <morguldir@protonmail.com>
# Contributor: is1 <is1@sdf.org>

_appauthor=sumerc
_appname=yappi
pkgname=python-${_appname}
pkgver=1.7.8
pkgrel=1
pkgdesc='A tracing profiler that is multithreading, asyncio and gevent aware.'

url="https://github.com/${_appauthor}/${_appname}"
license=('MIT')
arch=('x86_64')

makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
depends=('python' 'python-greenlet')

provides=("${_appname}")

source=("${pkgname}-${pkgver}.tgz"::"${url}/archive/v${pkgver}.tar.gz"
        "add-console-script.patch")
sha256sums=('9f2cb19c7c69c9071680d0fe1ed09ea802c1afe86bc479d308c26e5093126275'
            '744125caedec7844ff8dbb90db3e3cd7ae15e9a579a228123c39550bd0a44636')

prepare() {
    cd "${_appname}-${pkgver}/"

    patch -p1 -i ../add-console-script.patch pyproject.toml
}

build() {
    cd "${_appname}-${pkgver}/"

    python -m build --wheel --no-isolation
}

package() {
    cd "${_appname}-${pkgver}/"

    python -m installer --destdir="${pkgdir}" dist/*.whl

    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
