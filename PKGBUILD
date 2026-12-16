# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=tuxbake
pkgver=1.1.1
pkgrel=1
pkgdesc="Command line tool to build OpenEmbedded and Yocto images"
arch=('any')
url="https://tuxbake.org/"
license=('MIT')
depends=('python' 'python-yaml' 'python-tenacity' 'python-requests' 'tuxmake>=1.2.0' 'git')
optdepends=('docker: build in containers (default runtime)'
            'podman: build in containers'
            'repo: builds that fetch sources with a repo manifest')
makedepends=('python-build' 'python-installer' 'python-flit-core')
checkdepends=('python-pytest')
source=("https://files.pythonhosted.org/packages/source/t/tuxbake/tuxbake-$pkgver.tar.gz")
sha256sums=('d80937c0c807e93cf9b7fce543ade5b86fcddab50912f8502aff67707c0ced89')

prepare() {
  cd "$pkgname-$pkgver"
  if grep -q '^\[tool\.flit\.metadata\]' pyproject.toml; then
    sed -i -e 's/^\[tool\.flit\.metadata\]/[project]/' \
      -e 's/^\[tool\.flit\.scripts\]/[project.scripts]/' \
      -e 's/^module = .*/name = "tuxbake"\ndynamic = ["version", "description"]/' \
      -e 's/^requires = \[$/dependencies = [/' \
      -e '/^\(author\|author-email\|maintainer\|maintainer-email\|home-page\) = /d' \
      -e 's/^description-file = /readme = /' pyproject.toml
  fi
}

build() {
  cd "$pkgname-$pkgver"
  python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
  cd "$pkgname-$pkgver"
  if python -c 'import tuxmake' 2>/dev/null; then
    PYTHONPATH="$PWD" pytest
  fi
}

package() {
  cd "$pkgname-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
