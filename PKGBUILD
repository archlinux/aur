# Maintainer: Leonid Lednev <leonidledn at gmail dot com>
# Contributor: GI_Jack <GI_Jack@hackermail.com>
pkgname=python-pypsrp
pkgver=0.10.0
pkgrel=1
pkgdesc="Python PowerShell Remoting Protocol Client Library"
url="https://github.com/jborean93/pypsrp"
arch=('any')
license=('MIT')
depends=(
  'python>=3.10'
  'python-pyspnego>=0.7.0'
  'python-cryptography>=3.1'
  'python-requests>=2.27.0'
  'python-urllib3>=1.21.1'
)
makedepends=(
  'python-build'
  'python-installer'
  'python-wheel'
  'python-setuptools>=77.0.3'
  'git'
)
checkdepends=(
  'python-krb5>=0.3.0'
  'python-gssapi>=1.6.0'
  'python-pytest'
  'python-pytest-cov'
  'python-pytest-mock'
  'python-pyyaml'
  'python-requests-credssp'
  'python-types-pyyaml'
  'python-types-requests'
  'xmldiff'
)
optdepends=(
  'python-krb5>=0.3.0: for Kerberos authentication'
  'python-gssapi>=1.6.0: For Kerberos authentication'
  'python-requests-credssp>=2.0.0: for CredSSP authentication'
)
source=("git+$url#tag=v$pkgver")
b2sums=('5a82654f49acdeeef7638ee9c9d8a38bf07a1b9f7ef4c1176e374a889df10110827c47ada25adfff0dc44dd8f756f43eb895b51e4db9809370421b4dc003f269')

prepare() {
  git -C pypsrp clean -dfx
}

build() {
  cd pypsrp
  python -m build -wnx
}

check() {
  cd pypsrp
  python -m venv .venv --system-site-packages
  .venv/bin/python -m installer dist/*.whl
  .venv/bin/python -P -m pytest
}

package() {
  cd pypsrp
  python -m installer -d "$pkgdir" dist/*.whl
  install -Dm0644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

# vim: ts=2 sw=2 et:
