# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>

pkgname=python-array-record
_pkgname=${pkgname#python-}
_pkgname=${_pkgname/-/_}
pkgver=0.10.0
pkgrel=1
pkgdesc='An array format derived from Riegeli for IO efficiency'
arch=('x86_64')
url='https://github.com/google/array_record'
license=('Apache-2.0')
groups=('jax-ml')
depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'python-absl'
    'python-etils'
    'python-fsspec'  # etils[epath]
    'python-typing_extensions'  # etils[epath]
    'python-zipp'  # etils[epath]
)
makedepends=(
    'bazel'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
source=("python-$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3e78673bae0f4fd36e75738229a10789a69db677d93aa3af8958d241c2535024')

build() {
    cd "$_pkgname-$pkgver"

    local pyver=$(python -c 'import sys; print(sys.version_info.major, sys.version_info.minor, sep=".")')
    export JAVA_HOME=/usr/lib/jvm/java-21-openjdk

    # Bazel 9 no longer loads the Python and C++ proto rules implicitly.
    bazel --batch --output_user_root="$srcdir/bazel" build -c opt \
        --jobs=4 \
        --noincompatible_disable_autoloads_in_main_repo \
        --incompatible_autoload_externally=py_library,py_test,cc_proto_library \
        --cxxopt=-std=c++17 --host_cxxopt=-std=c++17 \
        --@rules_python//python/config_settings:python_version="$pyver" \
        --@google_cloud_cpp//google/cloud/storage:enable_grpc_metrics=False \
        //python:array_record_module.so

    local wheel="$srcdir/wheel"
    mkdir -p "$wheel/$_pkgname"/{beam,python}
    cp setup.py LICENSE MODULE.bazel "$wheel/"
    cp __init__.py "$wheel/$_pkgname/"
    cp beam/*.py "$wheel/$_pkgname/beam/"
    cp python/{__init__,array_record_data_source}.py \
        bazel-bin/python/array_record_module.so "$wheel/$_pkgname/python/"
    python -m build -nw "$wheel"
}

check() {
    cd "$_pkgname-$pkgver"
    export PYTHONPATH="$srcdir/wheel/$_pkgname"
    export TEST_TMPDIR="$srcdir/test-tmp"
    mkdir -p "$TEST_TMPDIR"
    python python/array_record_module_test.py
    python python/array_record_data_source_test.py
}

package() {
    cd "$_pkgname-$pkgver"
    install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    python -m installer --compile-bytecode 1 --destdir "$pkgdir" \
        $srcdir/wheel/dist/"$_pkgname-$pkgver"-*.whl
}
