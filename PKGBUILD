# Maintainer : bipin kumar <kbipinkumar@pm.me>

pkgname=python-scikit-learn-extra
_module=${pkgname#python-}
pkgver=0.3.1
pkgrel=1
pkgdesc='Python module for machine learning that extends scikit-learn'
arch=('x86_64')
url="https://github.com/scikit-learn-contrib/scikit-learn-extra"
license=('MIT')
depends=(
        'python'
        'python-scikit-learn'
        'python-matplotlib'
        'python-pytest'
        )
makedepends=(
            'python-build'
            'python-installer' 
            'python-wheel'
            'python-setuptools-scm'
            'python-oldest-supported-numpy'
            'cython'
            )
options=(!emptydirs)
source=("$_module-$pkgver.tar.gz::https://github.com/scikit-learn-contrib/scikit-learn-extra/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7e0c44ec2da5e501822555842f26b3255b328014c92e6325c46ef240674ff642')

build() {
    cd "$_module-$pkgver"
    python -m build --wheel --no-isolation
}

package() {
    cd "$_module-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 "$srcdir/$_module-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
