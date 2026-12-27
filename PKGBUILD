# Maintainer: lucas007 <lucaszhou007@163.com>
#
# -git package tracking the upstream main branch. Upstream ships release tags
# (v3.0.x) but the package follows git HEAD; _commit is pinned so builds are
# reproducible and lilac (update_on: GitHub commits API) can move it forward.
# That _commit diff line is also what satisfies the -git AUR gate (diffs
# containing only pkgver=/pkgrel= are never pushed to AUR).

_commit='6651c7a0890ee97b89336e46a4b025a5e6bc5ed1'
_pkgname='justoneapi-python'
pkgname=justoneapi-python-git
pkgver=3.0.147.r149.g6651c7a0
pkgrel=1
pkgdesc='OpenAPI-driven Python SDK for JustOneAPI (git version)'
arch=('any')
url='https://github.com/justoneapi/justoneapi-python'
license=('MIT')
depends=('python' 'python-httpx' 'python-pydantic')
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
checkdepends=('python-pytest' 'python-pyyaml')
provides=('justoneapi-python')
conflicts=('justoneapi-python')
source=("$_pkgname::git+$url.git#commit=$_commit")
b2sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  git describe --tags --long | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$_pkgname"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_pkgname"
  python -m pytest -q
}

package() {
  cd "$_pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
