# Maintainer: A. Karmanov <a.karmanov@inventati.org>

pkgname=gixy-next
pkgver=0.13.1
pkgrel=1
pkgdesc='Nginx configuration static analyzer'
arch=('any')
url='https://gixy.io'
license=('MPL-2.0')
depends=(
  'crossplane-gixy'  # Maintained crossplane fork
  'python'
  'python-configargparse'
  'python-jinja'
  'python-tldextract'
)
optdepends=(
  'python-requests: ReDoS checks via external API'  # namcap gives false-positive warning
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
checkdepends=('python-pytest')
conflicts=('gixy' 'gixy-git' 'gixy-ng' 'gixy-ng-git')
_srcname="Gixy-Next-${pkgver}"
_distname="gixy_next-${pkgver}-py3-none-any.whl"
source=("${_srcname}.tar.gz::https://github.com/MegaManSec/${pkgname}/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('31af6f0957ca5880bf01e3b37a6ca9fe1a26e049f76487af11be46de8150d8b703c2614be0f63f1d37a1d422f1ee22d4ce9f7057181da42dc6c55e98e703c141')
b2sums=('d49ef8c7c723afa073eb05752a53a225a4c651368c421a486f3769c855e2055abb5f32052e07cb6ffd8837f60e49100347abd6e77c6cd52eb6e6fba397c70043')

build() {
  cd "$_srcname"
  python -m build --wheel --no-isolation
}

check() {
  cd "$_srcname"
  pytest
}

package() {
  cd "$_srcname"
  python -m installer --destdir="$pkgdir" "dist/${_distname}"
}
