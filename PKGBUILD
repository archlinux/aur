# Maintainer: Aashish Thapa <aashishthapa520@gmail.com>
pkgname=python-plainshark
_pkgname=plainshark
pkgver=0.1.4
pkgrel=1
pkgdesc="Turn plain English into Wireshark/tshark display filters, offline"
arch=('any')
url="https://github.com/aashish-thapa/plainshark"
license=('Apache-2.0')
depends=('python')
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-setuptools')
optdepends=('wireshark-cli: grep pcaps and watch live traffic'
            'llama.cpp: serve the local model for offline `ask`')
source=("https://files.pythonhosted.org/packages/source/${_pkgname::1}/${_pkgname}/${_pkgname}-${pkgver}.tar.gz")
sha256sums=('c4353ee1718cd9e29a05e56565334ae521a412875440dc6c1058ee78e197ca6c')

build() {
  cd "${_pkgname}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${_pkgname}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
