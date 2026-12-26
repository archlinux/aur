# Maintainer: Julien Nicoulaud <julien.nicoulaud@gmail.com>
pkgname=rainbow-git
pkgver=3.0.0.481.38a9bf6
pkgrel=1
pkgdesc="Colorize commands output or STDIN using patterns."
arch=(any)
url="https://github.com/nicoulaj/rainbow"
license=(GPL-3.0-or-later)
depends=('python>=3.11')
makedepends=('git'
             'python-build'
             'python-installer'
             'python-hatchling'
             'python-jinja')
changelog=Changelog
provides=(rainbow)
conflicts=(rainbow)
source=("${pkgname}::git+https://github.com/nicoulaj/rainbow")
sha256sums=('SKIP')

pkgver() {
  cd ${pkgbase}
  printf "%s.%s.%s" "$(git describe --tags --abbrev=0|cut -dv -f2|cut -d- -f1)" \
                    "$(git rev-list --count HEAD)" \
                    "$(git rev-parse --short HEAD)"
}

build() {
  cd ${pkgbase}
  rm -rf dist
  python -m build --wheel --no-isolation
}

package() {
  cd ${pkgbase}
  python -m installer --destdir="${pkgdir}" dist/*.whl
}
