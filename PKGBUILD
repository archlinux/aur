# Maintainer: Étienne Pflieger <etienne@pflieger.bzh>
pkgname=edgar-ssh
_upname=edgar
pkgver=7.1
pkgrel=1
pkgdesc="A small utility to maintain SSH config files"
arch=("any")
url="https://git.umaneti.net/${_upname}/about/"
license=("WTFPL")
depends=("python" "python-yaml")
makedepends=("python-flit-core" "python-build" "python-installer" "python-wheel")
source=("https://git.umaneti.net/${_upname}/snapshot/${_upname}-${pkgver}.tar.gz")
sha256sums=('94b5994b1b7e4693f0c7fc11be9b3b9f46a9862c13f0692d8c7f1172b3d28628')

build() {
    cd "${_upname}-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "${_upname}-$pkgver"
    python -m installer --destdir="$pkgdir" "dist/${_upname}-${pkgver}-py3-none-any.whl"
    install -D -m644 LICENSE "${pkgdir}/usr/share/licenses/${_upname}/LICENSE"
}
