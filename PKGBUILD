# Maintainer: Midov <midov@midov.pl>

pkgname=python-html-sanitizer
_name=html_sanitizer
pkgver=2.8.0
pkgrel=1
pkgdesc="Allowlist-based and very opinionated HTML sanitizer that can be used both for untrusted and trusted sources."
arch=('any')
url="https://pypi.org/project/html-sanitizer/"
license=('BSD-3-Clause')
depends=('python' 'python-lxml-html-clean')
makedepends=('python-setuptools' 'python-hatchling' 'python-build' 'python-installer')
optdepends=('python-django: Ships with a module that can use Django settings') 
source=("https://files.pythonhosted.org/packages/af/50/090382bdd6533fec92177c687a9a5624ef13d6b8f8c3c42b8c500c690709/${_name}-${pkgver}.tar.gz")
sha256sums=('78fb6991a66f3a3da97d31d1ed0a6157f9d2b959deb111f83c4908f945c1ba0a')

build() {
  cd "${srcdir}/${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

package() {
  cd "${srcdir}/${_name}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 "${srcdir}/${_name}-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
