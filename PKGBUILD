# Maintainer: Leonid Lednev <leonidledn at gmail dot com>
# Contributor: GI_Jack <GI_Jack@hackermail.com>
# Contributor: dreieck (https://aur.archlinux.org/account/dreieck)
pkgname=python-arc4
pkgver=0.6.1
pkgrel=1
pkgdesc="A small and insanely fast ARCFOUR (RC4) cipher implementation for Python"
arch=('aarch64' 'armv7h' 'i686' 'x86_64' 'riscv64')
url="https://github.com/manicmaniac/arc4"
license=("MIT")
depends=(
  'glibc'
  'python>=3.11'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-wheel'
  'python-setuptools'
)
checkdepends=(
  'python-pytest'
)
source=("git+$url#tag=$pkgver")
b2sums=('f2831de46f9f770f210fd1da86a201ec02b44d97aec80a165b5abbbc23ece6354bbd9b76c4e118f41d57834b5df5eb95b86ad7699bc90d487031c869dc76414a')

prepare() {
  git -C arc4 clean -dfx
}

build() {
  cd arc4
  python -m build -wnx
}

check() {
  cd arc4
  python -m venv .venv --system-site-packages
  .venv/bin/python -m installer dist/*.whl
  .venv/bin/python -P -m pytest
}

package() {
  cd arc4
  python -m installer -d "$pkgdir" dist/*.whl
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm0644 README.rst -t "$pkgdir/usr/share/doc/$pkgname"
}

# vim: ts=2 sw=2 et:
