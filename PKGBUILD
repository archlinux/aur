# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-torch-einops-utils
_name=torch-einops-utils
pkgver=0.2.11
pkgrel=1
# Upstream does not tag releases. Pin the commit that set version 0.2.11.
_commit=324b2e1316ffb7c12f71a9d4429e5d9eff74decf
_stable_commit=54823d08f30e7a68f33a7689669620ee85427f30
pkgdesc="PyTorch and einops tensor utilities used by lucidrains' model libraries"
arch=('any')
url="https://github.com/lucidrains/torch-einops-utils"
license=('MIT')
depends=(
    'python'
    'python-einops>=0.8.1'
    # Imported at module level by torch_einops_utils, although not declared.
    'python-numpy'
    # Imported at module level by the public save_load submodule.
    'python-packaging'
    'python-pytorch>=2.5'
)
makedepends=('python-build' 'python-hatchling' 'python-installer')
checkdepends=(
    'python-pytest'
    # Two upstream tests use torch.compile. Its CPU Inductor backend imports
    # setuptools, which the official PyTorch package does not declare.
    'python-setuptools'
)
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz"
        "stable-$_stable_commit.py::https://raw.githubusercontent.com/lucidrains/torch-einops-utils/$_stable_commit/torch_einops_utils/stable_softmax.py"
        "restore-stable-kl-dispatch.patch")
sha256sums=('030a8abd2a914863131e586196b59a764a6a6c49d15d5adda5a52615024daeff'
            'dea44e66a42cdbc01637615facdcf450bdda9c456c5633d4ec69fefbe0b55224'
            '49d4c0dc45bb7f52962e51453aeea4414ade039c49a32c37cec0e05cc25bf1bc')

prepare() {
    cd "$_name-$_commit"
    # The release imports stable.py, but only commits the re-export module.
    # Restore the implementation from the last upstream revision containing it.
    test ! -e torch_einops_utils/stable.py
    install -m644 "$srcdir/stable-$_stable_commit.py" torch_einops_utils/stable.py
    patch -Np1 -i "$srcdir/restore-stable-kl-dispatch.patch"
}

build() {
    cd "$_name-$_commit"
    python -m build --wheel --no-isolation
}

check() {
    cd "$_name-$_commit"
    local site
    site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    rm -rf "$srcdir/check-root" "$srcdir/check-suite"
    python -m installer --destdir="$srcdir/check-root" dist/*.whl
    # Run the complete upstream suite outside the checkout against the
    # staged wheel. Upstream's pytest configuration only adds the checkout.
    mkdir -p "$srcdir/check-suite"
    cp -a tests "$srcdir/check-suite/"
    cd "$srcdir/check-suite"
    CUDA_VISIBLE_DEVICES='' PYTHONPATH="$srcdir/check-root$site" \
        python -P -m pytest -ra tests
    PYTHONPATH="$srcdir/check-root$site" python -P - "$srcdir/check-root" <<'PY'
import sys
from pathlib import Path
import torch_einops_utils
assert Path(torch_einops_utils.__file__).resolve().is_relative_to(Path(sys.argv[1]).resolve())
PY
}

package() {
    cd "$_name-$_commit"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
