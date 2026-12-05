# Maintainer: Leonid Lednev <leonidledn at gmail dot com>
_name=wim-nxc
pkgname="python-$_name"
pkgver=0.1.0
pkgrel=1
pkgdesc="Small, pure-Python, read-only reader for Windows Imaging (WIM) files; NetExec fork"
arch=('any')
url="https://github.com/Pennyw0rth/$_name"
license=('BSD-2-Clause')
depends=(
  'python>=3.11'
)
makedepends=(
  'python-build'
  'python-wheel'
  'python-installer'
  'python-flit-core>=3.12'
  'git'
)
checkdepends=(
  'python-pytest>=8'
)
source=("git+$url#tag=v$pkgver")
b2sums=('90cfcc0a406d49581dfc2e1f0edb46ba4f45dc07ea578d46c8c83a1701530fa79843973aabe4c6b56d178465230d761ca611aed7870028a3ade354619c0ef82c')

prepare() {
  git -C "$_name" clean -dfx
}

build() {
  cd "$_name"
  python -m build -wnx
}

check() {
  cd "$_name"
  python -m venv .venv --system-site-packages
  .venv/bin/python -m installer dist/*.whl
  .venv/bin/python -P -m pytest
}

package() {
  cd "$_name"
  python -m installer -d "$pkgdir" dist/*.whl
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim: ts=2 sw=2 et:
