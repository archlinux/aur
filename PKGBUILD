# Maintainer: Leonid Lednev <leonidledn at gmail dot com>
# Contributor: GI_Jack <GI_Jack@hackermail.com>
# Contributor: dreieck (https://aur.archlinux.org/account/dreieck)
pkgname=python-arc4
pkgver=0.6.0
pkgrel=1
pkgdesc="A small and insanely fast ARCFOUR (RC4) cipher implementation for Python"
arch=('aarch64' 'armv7h' 'i686' 'x86_64')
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
source=("git+$url#tag=$pkgver")
b2sums=('15d9ff8420038eefc526cd71d4d1e551e8cdf3e3578190c803e5ee073f32cef19ad3f53af3d5c7fc00ef2847f58354af09df43aaf8f7eac9232ba2a416de28a5')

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
  .venv/bin/python -P -m unittest
}

package() {
  cd arc4
  python -m installer -d "$pkgdir" dist/*.whl
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm0644 README.rst -t "$pkgdir/usr/share/doc/$pkgname"
}

# vim: ts=2 sw=2 et:
