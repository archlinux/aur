# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=python-tfp-nightly
_name=tfp_nightly
_basever=0.26.0
_date=20261228
pkgver=${_basever}.dev${_date}
pkgrel=1
pkgdesc="Probabilistic reasoning and statistical analysis in TensorFlow and JAX (nightly build)"
arch=(any)
url="https://github.com/tensorflow/probability"
license=(Apache-2.0)
depends=(python
         python-absl
         python-cloudpickle
         python-decorator
         python-dm-tree
         python-gast
         python-numpy
         python-packaging
         python-six
         python-wrapt)
optdepends=('python-jax: JAX substrate (tensorflow_probability.substrates.jax)'
            'python-scipy: random generators and statistical testing utilities'
            'python-matplotlib: STS plotting'
            'python-pandas: STS holiday and seasonality utilities'
            'python-tqdm: progress bars'
            'python-opt_einsum: experimental.marginalize'
            'python-tensorflow: TensorFlow backend'
            'python-tf-keras: TensorFlow backend')
makedepends=(python-installer)
checkdepends=(python-jax python-scipy)
provides=("python-tensorflow-probability=${_basever}")
conflicts=(python-tensorflow-probability)
# The wheel ships no licence file; LICENSE is unchanged since the last release tag
source=("https://files.pythonhosted.org/packages/py2.py3/${_name::1}/${_name}/${_name}-${pkgver}-py2.py3-none-any.whl"
        "LICENSE-tfp::https://raw.githubusercontent.com/tensorflow/probability/v0.25.0/LICENSE")
sha256sums=('911877fb84a13fc83c311a0585acb12069d0459d3b379f406b7c66e517ec7ebf'
            'a225c68fd1a16cb5dba1e12ab4ffafd0d3e7f10e86b702a483b528dd413dcfd1')

check() {
    python -m installer --destdir="$srcdir/test-site" "${_name}-${pkgver}-py2.py3-none-any.whl"
    local _purelib=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    PYTHONPATH="$srcdir/test-site$_purelib" python -P -c '
import numpy as np
import scipy.stats
from tensorflow_probability.substrates import jax as tfp
x = np.linspace(-3, 3, 7)
lp = np.asarray(tfp.distributions.Normal(0.5, 2.0).log_prob(x))
np.testing.assert_allclose(lp, scipy.stats.norm(0.5, 2.0).logpdf(x), rtol=1e-6)
'
}

package() {
    python -m installer --destdir="$pkgdir" "${_name}-${pkgver}-py2.py3-none-any.whl"
    install -Dm644 LICENSE-tfp "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
