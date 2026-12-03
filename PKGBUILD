# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=python-ads
_name=${pkgname#python-}
pkgver=0.13.0
pkgrel=1
pkgdesc="A Python Module to Interact with NASA's ADS that Doesn't Suck™"
arch=(any)
url="https://github.com/andycasey/ads"
license=('custom')
groups=()
makedepends=('python-build' 'python-installer')
depends=(python-six python-requests python-werkzeug python-mock)
provides=()
conflicts=("${pkgname}-git")
replaces=()
backup=()
options=(!emptydirs)
install=
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('28b86893f736510493a49051de8eff7543140f34eb0934c62375113ddf84eba4')
build() {
    cd "$srcdir/$_name-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$srcdir/$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
}

