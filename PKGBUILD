# Maintainer: t4k1t <t4k1t plus aur at protonmail dot com>
_pkgname=siun
pkgname=$_pkgname
pkgver=2.2.2
pkgrel=1
pkgdesc="siun stands for, and tries to answer, the question Should I upgrade now?"
arch=('any')
url="https://github.com/t4k1t/siun"
license=('MIT')
depends=(
    'python-click'
    'python-pydantic'
    'python-feedparser'
    'python-dbus'
)
makedepends=(
    'uv'
    'python-installer'
)
provides=($_pkgname)
source=(https://github.com/t4k1t/siun/archive/refs/tags/v"${pkgver}".tar.gz)
b2sums=('6633a2556c66b37cc1502729f7a476b5f27dc3dd4c7f613dfb40187f649e789b773c49dda57b6ae509dfccf46e0aee1e6437f29144a22297349e7b4c0e74c5a1')


build() {
    cd siun-"${pkgver}"
    uv build --wheel
}

package() {
    cd siun-"${pkgver}"
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "docs/man/${pkgname}.1.gz" "${pkgdir}/usr/share/man/man1/${pkgname}.1.gz"
    install -Dm644 "docs/man/${pkgname}-check.1.gz" "${pkgdir}/usr/share/man/man1/${pkgname}-check.1.gz"
    install -Dm644 "docs/man/${pkgname}-news.1.gz" "${pkgdir}/usr/share/man/man1/${pkgname}-news.1.gz"
    install -Dm644 "docs/man/${pkgname}.5.gz" "${pkgdir}/usr/share/man/man5/${pkgname}.5.gz"
    python -m installer --destdir="$pkgdir" dist/*.whl
}
