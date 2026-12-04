# Maintainer: csmantle <aur at csmantle dot top>

_pkgname=annotations
pkgname="$_pkgname"-git
pkgver=0.2.r1.g168bb52
pkgrel=1
pkgdesc='Tool to manage Ubuntu kernel .config'
arch=('any')
url='https://github.com/arighi/annotations'
license=('GPL-3.0-only')
depends=('python' 'python-argcomplete')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=('git+https://github.com/arighi/annotations.git')
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir"/annotations
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir"/annotations
  python -m build --wheel --no-isolation
}

check() {
  cd "$srcdir"/annotations
  python -m pytest tests
}

package() {
  cd "$srcdir"/annotations

  python -m installer --destdir="$pkgdir" dist/*.whl
  register-python-argcomplete annotations >annotations.bash-completion
  install -vDm644 annotations.bash-completion "$pkgdir"/usr/share/bash-completion/completions/annotations
  install -vDm644 README.md "$pkgdir"/usr/share/doc/"$pkgname"/README.md
  install -vDm644 LICENSE "$pkgdir"/usr/share/licenses/"$pkgname"/LICENSE
}
