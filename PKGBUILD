# Maintainer: keemcophoff
pkgname=apm-git
pkgver=0.39.2.r249.g45a49d9cf4
pkgrel=1
pkgdesc='Agent Package Manager (microsoft/apm) built from git'
arch=('any')
url='https://github.com/microsoft/apm'
license=('MIT')
depends=(
  'python'
  'python-click'
  'python-colorama'
  'python-yaml'
  'python-requests'
  'python-urllib3'
  'python-certifi'
  'python-truststore'
  'python-frontmatter'
  'python-tomli'
  'python-toml'
  'python-tomlkit'
  'python-rich'
  'python-rich-click'
  'python-watchdog'
  'python-gitpython'
  'python-ruamel-yaml'
  'python-filelock'
  'python-websockets'
  'git'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
provides=('apm')
conflicts=('apm')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

# Upstream cuts patch releases from release/* branches, so main's nearest tag lags behind.
_latest_release() {
  git tag -l 'v[0-9]*.[0-9]*.[0-9]*' --sort=-v:refname | head -1 | sed 's/^v//'
}

prepare() {
  cd "$pkgname"
  sed -i "0,/^version = .*/s//version = \"$(_latest_release)\"/" pyproject.toml
}

pkgver() {
  cd "$pkgname"
  printf '%s.%s' "$(_latest_release)" \
    "$(git describe --long --tags --match 'v*' | sed 's/^.*-\([0-9]*\)-g/r\1.g/')"
}

build() {
  cd "$pkgname"
  rm -rf dist
  python -m build --wheel --no-isolation
}

package() {
  cd "$pkgname"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
