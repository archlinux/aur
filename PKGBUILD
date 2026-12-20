# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-bayespy
pkgdesc='Variational Bayesian inference and probabilistic graphical models'
pkgver=0.6.6
pkgrel=1
url=https://bayespy.org
arch=(any)
license=(MIT)
checkdepends=(python-pytest python-matplotlib)
makedepends=(python-build python-installer python-wheel python-setuptools)
depends=(python python-numpy python-scipy python-h5py python-truncnorm)
optdepends=('python-matplotlib: plotting' 'python-nose: upstream testing helpers')
source=('python-bayespy-76db9211526ce448cb0f4ccb778c640da9763ce9.tar.gz::https://github.com/bayespy/bayespy/archive/76db9211526ce448cb0f4ccb778c640da9763ce9.tar.gz')
sha256sums=(715c8524b177786a9ef2e4399046b490e6db2dba60853a3236888f6cfcc23294)

prepare() {
  mv bayespy-76db9211526ce448cb0f4ccb778c640da9763ce9 source
  cd source
  # NumPy no longer implicitly converts a length-one array to a scalar.
  sed -i 's/msg\[0\]\[2,2\] = m\[0\]$/msg[0][2,2] = m[0].item()/' bayespy/inference/vmp/nodes/tests/test_node.py
  python - <<'PY'
from pathlib import Path
p=Path('bayespy/inference/vmp/nodes/node.py')
s=p.read_text()
old='            m_parent[parent_slices] = m_child[child_slices]'
new='''            message = m_child[child_slices]
            if np.ndim(m_parent[parent_slices]) == 0 and np.size(message) == 1:
                message = np.asarray(message).item()
            m_parent[parent_slices] = message'''
assert s.count(old) == 1
p.write_text(s.replace(old,new))
PY
  # The tagged release must not acquire a build-date development suffix.
  sed -i 's/^tag_build=.*/tag_build=/; s/^tag_date=.*/tag_date=false/' setup.cfg
}

build() {
  cd source
  python -m build --wheel --no-isolation
}

check() {
  python -m venv --system-site-packages --without-pip "$srcdir/check-env"
  "$srcdir/check-env/bin/python" -m installer source/dist/*.whl
  "$srcdir/check-env/bin/python" -I -m pytest --import-mode=importlib -v \
    source/bayespy --junitxml="$srcdir/pytest-results.xml"
}

package() {
  cd source
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
