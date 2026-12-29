# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=python-margarine
_name=${pkgname#python-}
pkgver=2.4.1
pkgrel=2
pkgdesc="Posterior Sampling and Marginal Bayesian Statistics"
arch=(any)
url="https://github.com/htjb/margarine"
license=(MIT)
depends=(python
         python-flax
         python-jax
         python-optax
         python-orbax-checkpoint
         # upstream requires tfp-nightly: TFP 0.25.0 cannot import with JAX >= 0.12
         python-tfp-nightly
         python-tqdm
         python-yaml)
makedepends=(python-build python-installer python-setuptools python-wheel)
checkdepends=(python-pytest)
options=(!emptydirs)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('a636c5244e603f08565d7df561f0ca8c40254ea19366c3fbdd19eb0981d31543')

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$PWD/test-site" dist/*.whl
    local _purelib=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    PYTHONPATH="$PWD/test-site$_purelib" python -P -m pytest tests
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
