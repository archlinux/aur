# Maintainer: Will Handley <wh260@cam.ac.uk> (aur.archlinux.org/account/wjhandley)
pkgname=python-class
pkgver=3.4.5
pkgrel=1
pkgdesc="CLASS: Cosmic Linear Anisotropy Solving System"
arch=(x86_64)
url="https://github.com/lesgourg/class_public"
license=(LGPL-3.0-or-later)
depends=(glibc libgcc libstdc++ python python-numpy python-scipy)
optdepends=("python-matplotlib: spectral distortion PCA helper script")
makedepends=(cython python-build python-installer python-setuptools python-wheel python-yaml)
options=(!emptydirs)
source=("class_public-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('29f657f5fcda9a1a8cbb8da96dba2ae132177a4317758dead8ef693bf2284cff')

build() {
  cd "$srcdir/class_public-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir/class_public-${pkgver}"
  local _site="$PWD/test-install"
  rm -rf "$_site"
  python -m installer --destdir="$_site" dist/*.whl
  local _sitepkgs=$(python -c 'import sysconfig; print(sysconfig.get_path("platlib"))')
  cd "$srcdir"
  PYTHONPATH="$_site$_sitepkgs" python -c '
from classy import Class
c = Class()
c.set({"output": "tCl,mPk", "P_k_max_1/Mpc": 1.0})
c.compute()
assert c.raw_cl(100)["tt"][50] > 0
assert c.pk(0.1, 0.0) > 0
print("sigma8", c.sigma8())
'
}

package() {
  cd "$srcdir/class_public-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 COPYING.LESSER "$pkgdir/usr/share/licenses/$pkgname/COPYING.LESSER"
}
