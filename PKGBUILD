# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=python-sbi
_name=${pkgname#python-}
pkgver=0.28.1
pkgrel=1
pkgdesc="sbi: simulation-based inference"
arch=(any)
url="https://github.com/sbi-dev/sbi"
license=(Apache-2.0)
depends=(python
         python-joblib
         python-matplotlib
         python-nflows
         python-numpy
         python-pillow
         python-pytorch
         python-scikit-learn
         python-scipy
         python-skorch
         python-tqdm
         python-zuko
         tensorboard)
optdepends=('python-pymc: PyMC posterior sampling'
            'python-pyro-ppl: Pyro posterior sampling')
makedepends=(python-build python-installer python-setuptools python-wheel)
checkdepends=(python-pyro-ppl python-pytest python-pytest-harvest python-pytest-mock python-pytest-xdist)
# GitHub tag: the PyPI sdist omits the mini_sbibm reference files the tests load
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a295c1310f9e6039e6e8ec64c3ad2b032f5430f9b73cb77d56ebcf4e2034a167')

build() {
    cd "$_name-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$PWD/test-site" dist/*.whl
    local _purelib=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    local pytest_options=(
        # Upstream CI's fast CPU selection
        -n auto -m "not slow and not gpu"
        # Need tabpfn, which is not packaged
        --deselect 'tests/npe_nle_builder_integration_test.py::test_npe_pfn_posterior_parameters_select_the_sampler'
        --deselect 'tests/npe_nle_builder_integration_test.py::test_npe_pfn_warns_when_it_leaves_simulations_out'
        --deselect 'tests/npe_nle_builder_integration_test.py::test_filtered_direct_raises_when_filter_returns_too_many_indices'
        # Need pymc >= 5.28.1 (optional dependency; the AUR has 5.22)
        --deselect 'tests/mcmc_test.py::test_pymc_target_accept_default_and_override'
        --deselect 'tests/posterior_sampler_test.py::test_api_posterior_sampler_set[1-nuts_pymc]'
        --deselect 'tests/posterior_sampler_test.py::test_api_posterior_sampler_set[1-hmc_pymc]'
        --deselect 'tests/posterior_sampler_test.py::test_api_posterior_sampler_set[1-slice_pymc]'
    )
    PYTHONPATH="$PWD/test-site$_purelib" python -P -m pytest "${pytest_options[@]}" tests
}

package() {
    cd "$_name-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
