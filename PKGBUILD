# Maintainer: Fabrix Xm <fabrix.xm@gmail.com>
pkgname=lesana
pkgver=0.11.0
pkgrel=1
pkgdesc="Manage collection inventories throught yaml files, develop version"
arch=('any')
url="https://lesana.trueelena.org/"
license=(AGPL-3.0-or-later)
depends=('python' 'python-dateutil' 'python-jinja' 'python-ruamel-yaml' 'python-xapian' 'python-setuptools' 'python-hazwaz')
optdepends=(
    'python-argcomplete: enable commandline tab completion'
    'git: git integration'
    'sh: git integration'
    'python-gitpython: git integration'
) 
makedepends=(python-build python-installer python-wheel)
source=("https://git.sr.ht/~valhalla/$pkgname/archive/v$pkgver.tar.gz"
		pyproject.toml.patch)
sha256sums=('c8fe9e707fa171622fe278cb19b9b5de6fe4f70c65a4c56a4a3e541b6c4cae0a'
            'c6d9033ccd0acf2da58b0ea8088c5d1b8c60a5bc347036e74cb161719156ef4d')

export SETUPTOOLS_SCM_PRETEND_VERSION_FOR_LESANA="$pkgver"

prepare() {
    cd "${pkgname}-v${pkgver}"
    rm -fr dist/*.whl
    patch --forward --strip=1 --input=../pyproject.toml.patch
}

build() {
  cd "${pkgname}-v${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${pkgname}-v${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
}
