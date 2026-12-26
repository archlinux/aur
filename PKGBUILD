# Maintainer: Julien Nicoulaud <julien.nicoulaud@gmail.com>
pkgname=rainbow
pkgver=3.0.0
pkgrel=1
pkgdesc="Colorize commands output or STDIN using patterns."
arch=(any)
url="https://github.com/nicoulaj/rainbow"
license=(GPL-3.0-or-later)
depends=('python>=3.11')
makedepends=('python-build'
             'python-installer'
             'python-hatchling'
             'python-jinja')
changelog=Changelog
conflicts=('rainbow-git')
source=("https://files.pythonhosted.org/packages/source/${pkgname:0:1}/${pkgname}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('8600c2ed84afb2a30851d6da3d628c1d4ab3657e628296c45213c1c2f5c9bd32')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
}
