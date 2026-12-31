# Maintainer: Leonid Lednev <leonidledn at gmail dot com>
_name=bloodhound
pkgname="python-$_name-ce"
pkgver=1.10.0
_commit=cd21b8228c8cf881017a28b9ef2e567958d735a6
pkgrel=1
pkgdesc="Python based ingestor for BloodHound"
arch=('any')
url="https://github.com/dirkjanm/$_name.py"
license=('MIT')
depends=(
  'python>=3.7'
  'python-dnspython'
  'python-ldap3>=2.5'
  'python-ldap3-ad-auth>=0.1.0'
  'python-pyasn1>=0.4'
  'python-pycryptodome'
  'impacket>=0.9.17'
)
makedepends=(
  'python-build'
  'python-wheel'
  'python-installer'
  'python-setuptools>=42.0.0'
  'git'
)
conflicts=("python-$_name")
source=("$_name::git+$url?signed#commit=$_commit")
b2sums=('7abdcc24d40eb8c820ba83e433304b0ff7cb871707d6af46199ab0cdde2b95bbf022802f43a11f5a008350faf2394e206bcdcef5d652bb7634f52f6409a2a8bd')
validpgpkeys=('6D29A790AA820F7A51602DDC79653F553AEA621E') # Dirk-jan Mollema <dirkjan@outsidersecurity.nl>

prepare() {
  git -C "$_name" clean -dfx
}

build() {
  cd "$_name"
  python -m build -wnx
}

package() {
  cd "$_name"
  python -m installer -d "$pkgdir" dist/*.whl
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim: ts=2 sw=2 et:
