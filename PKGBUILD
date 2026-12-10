# Maintainer: Xu Zeyi <zeyi2@nekoarch.cc>

pkgname=acp-gh
_repo=acp
pkgver=1.9.0
pkgrel=1
pkgdesc='Automatic Commit Pusher (acp) - CLI tool to create GitHub PRs from staged changes'
arch=('any')
url='https://github.com/vbvictor/acp'
license=('GPL-2.0-only')
depends=(
  'python'
  'python-argcomplete'
  'git'
  'github-cli'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=(
  'python-pytest'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('761ff107a8950252a411acbf77617f711ebf25999159421eca1971f333222f80')

build() {
  cd "$_repo-$pkgver"
  python -m build --wheel --no-isolation --skip-dependency-check
}

check() {
  cd "$_repo-$pkgver"
  pytest test_acp.py
}

package() {
  cd "$_repo-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
