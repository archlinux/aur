# Maintainer:  dreieck (https://aur.archlinux.org/account/dreieck)
# Contributor: Nathan Lowe

pkgname=python2-pyro3
pkgver=3.16
pkgrel=1
pkgdesc='Distributed object middleware for Python (RPC): Version 3, for Python 2.'
url='https://pypi.org/project/Pyro/'
arch=('any')
license=('MIT')
depends=('python2')
makedepends=('python2-setuptools')
source=("Pyro-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/61/68/0978adae315261b87acd216517c2c7f00780396e4d1426c5412458c6a28f/Pyro-${pkgver}.tar.gz")
sha256sums=('1bed508453ef7a7556b51424a58101af2349b662baab7e7331c5cb85dbe7e578')

package() {
  depends=('python2')

  cd "Pyro-${pkgver}"

  python2 setup.py install --root="${pkgdir}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/$pkgname/LICENSE"
}
