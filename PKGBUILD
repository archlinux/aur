# Maintainer: Leonid Lednev <leonidledn at gmail dot com>
pkgname=python-dploot
pkgver=4.1.4
pkgrel=1
_commit=c10aaa9394910961ca97eeba28d95388aacc02e0
pkgdesc="DPAPI looting remotely in Python"
arch=('any')
url="https://github.com/zblurx/dploot"
license=('MIT')
depends=(
  'python>=3.10'
  'impacket>=0.13.0'
  'python-cryptography>=40.0.1'
  'python-pyasn1>=0.4.8'
  'python-lxml>=5.0'
  'python-pypsrp>=0.9.1'
  'python-questionary>=2.1.1'
  'python-pycryptodomex'
)
makedepends=(
  'python-build'
  'python-wheel'
  'python-installer'
  'python-poetry-core>=1.0.0'
  'git'
)
source=("git+$url#commit=$_commit")
b2sums=('fe5c078ad9465cf8432ab2ac2cb446797e7b005cf236417ae5ab57ff0458e24e612d49de06afd4a545b07caeb7a2e5bd9293329f6e63739014ee0273f7b68d69')

prepare() {
  git -C dploot clean -dfx
}

build() {
  cd dploot
  python -m build -wnx
}

package() {
  cd dploot
  python -m installer -d "$pkgdir" dist/*.whl
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim: ts=2 sw=2 et:
