# Maintainer: Daniel Bershatsky <bepshatsky@yandex.ru>

pkgname=python-aqtp
_pkgname=${pkgname#python-}
pkgver=0.9.0
pkgrel=1
pkgdesc='Accurate Quantized Training for JAX'
arch=('any')
url='https://github.com/google/aqt'
license=('Apache-2.0')
groups=('jax-ml')
depends=(
    'python-absl'
    'python-flax'
    'python-jax'
    'python-numpy'
    'python-typing_extensions'
)
makedepends=('python-build' 'python-flit-core' 'python-installer')
checkdepends=('python-pytest')
optdepends=(
    'python-dacite: legacy quantization configuration'
    'python-dm-tree: legacy analysis utilities'
    'python-ml-collections: legacy model configuration'
    'python-pandas: legacy analysis utilities'
    'python-sacrebleu: legacy translation benchmarks'
    'python-sentencepiece: legacy translation benchmarks'
    'python-six: legacy translation benchmarks'
    'python-tensorflow: legacy training and metrics'
    'python-tensorflow-datasets: training examples'
    'python-tensorflow-text: legacy translation benchmarks'
)
options=('!emptydirs')
source=("https://files.pythonhosted.org/packages/source/a/$_pkgname/$_pkgname-$pkgver.tar.gz")
sha256sums=('a42f03f0de5ed54d0d0d9437741a44f6408eaed48103a3434f0ad405ff86874a')

prepare() {
    cd "$_pkgname-$pkgver"
    # The sdist omits the Flit backend. Its legacy setup.py still reports 0.1.0.
    cat >> pyproject.toml <<'EOF'

[build-system]
requires = ["flit_core"]
build-backend = "flit_core.buildapi"
EOF
}

build() {
    python -m build -nw "$_pkgname-$pkgver"
}

check() {
    cd "$_pkgname-$pkgver"
    JAX_PLATFORMS=cpu PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 python -m pytest -q \
        aqt/jax/v2/{aqt_tensor,config,flax/aqt_flax}_test.py
}

package() {
    cd "$_pkgname-$pkgver"
    install -Dm 644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    python -m installer --compile-bytecode=1 --destdir="$pkgdir" \
        dist/$_pkgname-$pkgver-*.whl

    cd "$pkgdir"/usr/lib/python*/site-packages
    find aqt -type f -name '*test*.py*' -delete
    sed -i '/test[^/]*\.py/d' "$_pkgname-$pkgver.dist-info/RECORD"
}
