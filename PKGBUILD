# Maintainer: Smoolak <smoolak@gmail.com>

_pkgname=skl2onnx
pkgname=python-skl2onnx
pkgver=1.21.0
pkgrel=1
pkgdesc='Convert scikit-learn models to ONNX'
arch=('any')
url='https://github.com/onnx/sklearn-onnx'
license=('Apache-2.0')
depends=(
    'python'
    'python-numpy'
    'python-onnx'
    'python-packaging'
    'python-scikit-learn'
    'python-scipy'
    # Arch's python-onnx 1.21 imports this at runtime but does not currently
    # declare it, so keep the compatibility dependency here until it does.
    'python-typing_extensions'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-wheel'
    'python-setuptools'
    'git'
)
checkdepends=(
    'python-pytest'
    'python-pytest-xdist'
    'python-numpy'
    'python-onnxruntime'
    'python-jinja'
    'python-pandas'
)
optdepends=(
    'python-pandas: for DataFrame type inference'
    'python-jinja: for ONNX operator code generation'
)
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/onnx/sklearn-onnx/archive/refs/tags/$pkgver.tar.gz"
    'radius-safe-index.patch'
    'onnx-1.21-integer-tree-attributes.patch'
    'current-dependencies.patch'
    'onnxruntime-1.27-labels.patch'
    'threshold-fixture-margin.patch'
    'scikit-learn-1.10-calibration.patch'
)
sha256sums=(
    '06ee01f636aec4f99ee211bfde1eb8a256a31391538e4fafd19634b36799c30f'
    '69655b56eefb5940487a855bfeb38929cc936bbdc0ea29971a8d4da484307487'
    '97baba298c7dc4c4029bf3a51710d166424fabb104b120d5ea7fd0b736435955'
    'd59c08223967859daf0caaa28c65c134b366d9be66f8f3f8af70444423a47b12'
    '0ee180480a8989c7a0aab7bede770abeb4f7c0859a1e1da693bc68944120e11c'
    'eabc0054eff1aab4ca553003dc49dc6698bd74b71a15b306e6b698a3be9dff86'
    'fd580cbde223461b8a5c12ecbf9ee4706e3ec252d839ca9b35d2d2f2dc247bb2'
)

prepare() {
    cd "sklearn-onnx-$pkgver"

    patch -Np1 --fuzz=0 -i "$srcdir/radius-safe-index.patch"
    patch -Np1 --fuzz=0 -i "$srcdir/onnx-1.21-integer-tree-attributes.patch"
    patch -Np1 --fuzz=0 -i "$srcdir/current-dependencies.patch"
    patch -Np1 --fuzz=0 -i "$srcdir/onnxruntime-1.27-labels.patch"
    patch -Np1 --fuzz=0 -i "$srcdir/threshold-fixture-margin.patch"
    patch -Np1 --fuzz=0 -i "$srcdir/scikit-learn-1.10-calibration.patch"
}

build() {
    cd "sklearn-onnx-$pkgver"
    python -m build --wheel --no-isolation
}

check() {
    cd "sklearn-onnx-$pkgver"
    local _checkroot="$srcdir/_check" _site _locale="$srcdir/_locale"
    local _bootstrap="$srcdir/_bootstrap"
    rm -rf "$_checkroot" "$_locale" "$_bootstrap"
    python -m installer --destdir="$_checkroot" dist/*.whl
    _site=$(python -c 'import site; print(site.getsitepackages()[0])')
    cp -a tests "$_checkroot/tests"
    mkdir -p "$_locale" "$_bootstrap"

    # ONNX Runtime's StringNormalizer nodes explicitly construct the named
    # en_US.UTF-8 C++ locale.  Minimal clean chroots only ship C.UTF-8, so
    # generate the required locale privately without modifying the host.
    localedef --no-archive -i en_US -f UTF-8 "$_locale/en_US.UTF-8"

    # Python 3.14 changed multiprocessing's POSIX default to forkserver.  A
    # handful of upstream conversion tests intentionally use local callables;
    # retain their historical fork semantics in the test process only.
    cat > "$_bootstrap/sitecustomize.py" <<'PY'
import multiprocessing

try:
    multiprocessing.set_start_method("fork")
except RuntimeError:
    pass
PY

    cd "$_checkroot"
    # Exercise every offline upstream test against the installed wheel. The
    # CPU execution provider is also available in CUDA-enabled ONNX Runtime.
    # The three exact TF-IDF nodes below unconditionally fetch the 20 Newsgroups
    # corpus from Figshare; no fixture or offline fallback is shipped upstream.
    LOCPATH="$_locale" LC_ALL=en_US.UTF-8 \
    PYTHONPATH="$_bootstrap:$_checkroot$_site:$_checkroot/tests" \
    PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
        pytest -ra --import-mode=importlib \
          -k 'not (test_x_issue_789 or test_x_issue_789_cdist)' \
          --deselect=tests/test_sklearn_tfidf_transformer_converter_sparse.py::TestSklearnTfidfVectorizerSparse::test_model_tfidf_transform_bug \
          --deselect=tests/test_sklearn_tfidf_vectorizer_converter_dataset.py::TestSklearnTfidfVectorizerDataSet::test_tfidf_20newsgroups \
          --deselect=tests/test_sklearn_tfidf_vectorizer_converter_dataset.py::TestSklearnTfidfVectorizerDataSet::test_tfidf_20newsgroups_nolowercase \
          tests

    # These two upstream tests each fit a 7,500-row Gaussian process (cubic
    # Cholesky cost). Run the two independent cases concurrently; they remain
    # part of the complete suite without needlessly serializing their cost.
    LOCPATH="$_locale" LC_ALL=en_US.UTF-8 \
    PYTHONPATH="$_bootstrap:$_checkroot$_site:$_checkroot/tests" \
    PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
    OPENBLAS_NUM_THREADS="${SLURM_CPUS_PER_TASK:-1}" \
    OMP_NUM_THREADS="${SLURM_CPUS_PER_TASK:-1}" \
        pytest -ra -p xdist.plugin -n 2 --dist=load --import-mode=importlib \
          tests/test_sklearn_gaussian_process_regressor.py::TestSklearnGaussianProcessRegressor::test_x_issue_789 \
          tests/test_sklearn_gaussian_process_regressor.py::TestSklearnGaussianProcessRegressor::test_x_issue_789_cdist

    PYTHONPATH="$_checkroot$_site" python - <<'PY'
import numpy as np
import onnx
from onnx.reference import ReferenceEvaluator
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from skl2onnx import to_onnx

x, y = load_iris(return_X_y=True)
x = x.astype(np.float32)
model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=300)).fit(x, y)
converted = to_onnx(model, x[:1], options={id(model[-1]): {"zipmap": False}})
onnx.checker.check_model(converted)
labels, probabilities = ReferenceEvaluator(converted).run(None, {"X": x[:12]})
np.testing.assert_array_equal(labels, model.predict(x[:12]))
np.testing.assert_allclose(probabilities, model.predict_proba(x[:12]), rtol=1e-4, atol=1e-5)
print("scikit-learn to ONNX reference-evaluator workflow passed")
PY
}

package() {
    cd "sklearn-onnx-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
