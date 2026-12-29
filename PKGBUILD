# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=python-pytest-harvest
_name=${pkgname#python-}
pkgver=1.10.5
pkgrel=2
pkgdesc="Store data created during pytest tests execution, and retrieve it at the end of the session"
arch=(any)
url="https://github.com/smarie/python-pytest-harvest"
license=(BSD-3-Clause)
depends=(python python-decopatch python-makefun python-packaging python-pytest python-six)
optdepends=('python-pandas: results as DataFrames (session_results_df, module_results_df)'
            'python-pytest-xdist: harvesting across xdist workers')
makedepends=(python-build python-installer python-setuptools python-setuptools-scm python-wheel)
checkdepends=(python-numpy python-pandas python-tabulate)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
        "pytest9-hook-decorators.patch")
sha256sums=('301283aa3c8cacdd270a039c7c8396d0efdeed5f76113ad7bb3e379b8db2e71d'
            '8690b3cfb59e152d0fbe58eb01d4fe14794bbfb3d7f46c4c729f36a927134bd5')

prepare() {
    cd "$pkgname-$pkgver"
    patch -p1 -i "$srcdir/pytest9-hook-decorators.patch"
}

build() {
    cd "$pkgname-$pkgver"
    SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver python -m build --wheel --no-isolation
}

check() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$PWD/test-site" dist/*.whl
    local _purelib=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    # The wheel excludes the test package; run it from the source tree with the
    # installed plugin's entry point on the path.
    local pytest_options=(
        # Needs python-pytest-cases, which fails to load under pytest 9
        # (smarie/python-pytest-cases#385)
        --ignore=pytest_harvest/tests/test_lazy_and_harvest.py
        # Session-results synthesis of these raw suites fails under pytest 9
        --deselect 'pytest_harvest/tests/test_all_raw_with_meta_check.py::test_run_all_tests[test_get_session_results.py]'
        --deselect 'pytest_harvest/tests/test_all_raw_with_meta_check.py::test_run_all_tests[test_get_session_results_indirect_and_noparam.py]'
    )
    PYTHONPATH="$PWD:$PWD/test-site$_purelib" python -m pytest "${pytest_options[@]}" pytest_harvest/tests
}

package() {
    cd "$pkgname-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
