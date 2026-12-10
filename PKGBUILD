# Maintainer: lucas007 <lucaszhou007@163.com>
# Contributor: acxz <akashpatel2008 at yahoo dot com>
# Contributor: Harley Wiltzer <harleyw@hotmail.com>
# Contributor: Filip Graliński <filipg at ceti dot pl>
# Contributor: Andrei Shadrikov <notvuvko@gmail.com>

# Self-contained PyPI wheel build of hydra-core. The AUR python-hydra-core
# (acxz, last updated 2023-05 at v1.3.2) builds from source with a setup.py
# that imports pkg_resources — removed in setuptools 84 — so it no longer
# builds on current Python. This -bin package owns the real python-hydra-core
# name via provides/conflicts and needs no java/antlr4/pkg_resources chain.
pkgname=python-hydra-core-bin
_name=hydra_core
pkgver=1.3.8
pkgrel=1
pkgdesc='A framework for elegantly configuring complex applications (PyPI wheel)'
arch=('any')
url='https://hydra.cc'
license=('MIT')
depends=('python' 'python-omegaconf' 'python-antlr4' 'python-packaging')
makedepends=('python-installer')
provides=("python-hydra-core=$pkgver")
conflicts=('python-hydra-core')
source=("${_name}-${pkgver}-py3-none-any.whl::https://files.pythonhosted.org/packages/13/69/8e5cf7ad847538fc180fbd06e8442b8bede53ee4852458a16e24231395e9/hydra_core-1.3.8-py3-none-any.whl")
sha512sums=('9ab93f83edb656a2c7affdc98153260e0cc3d79997b7c0d8d3a2542134a836e4c985ff6b43f41e10c925cac7e1d798a56e90e97ad25ca103029c0863ee5273a7')

package() {
  python -m installer --destdir="$pkgdir" \
    "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl \
      "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
