# Maintainer: Marcus Hoffmann <bubu@bubu1.eu>

pkgname=python-git-pw
pkgver=2.9.0
pkgrel=1
pkgdesc="Git-Patchwork integration tool"
arch=('any')
url="https://github.com/getpatchwork/git-pw"
license=('MIT')
depends=('python' 'python-click' 'python-humanize' 'python-yaml' 'python-requests' 'python-tabulate')
makedepends=('git' 'python-build' 'python-installer' 'python-pbr' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest')
source=(
  "${pkgname}::git+${url}.git#tag=${pkgver}"
  "0001-Replace-arrow-with-humanize.patch"
)
sha256sums=('SKIP'
            '61d2806170ff6ec00df26ee1b3ec8412264f0148622ac149beae4db84cbe237a')

prepare() {
  cd "${pkgname}"
  patch --forward --strip=1 --input="${srcdir}/0001-Replace-arrow-with-humanize.patch"
}

build() {
  cd "${pkgname}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${pkgname}"
  python -m pytest -vv
}

package() {
  cd "${pkgname}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 man/*.1 -t "${pkgdir}/usr/share/man/man1"
}
