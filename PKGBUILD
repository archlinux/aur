# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-pypptx-with-oxml
_name=pypptx_with_oxml
pkgver=1.0.3
pkgrel=1
pkgdesc='Create, read and update PowerPoint 2007+ (.pptx) files (OOXML fork)'
arch=('any')
url='https://github.com/opendatalab/pypptx-with-oxml'
license=('MIT')
depends=('python' 'python-pillow' 'python-xlsxwriter' 'python-lxml' 'python-typing_extensions')
makedepends=('python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/fb/d8/940fcaa6a1f3763d72751b6bc8054f40beeacd6e9e5b19069c6c73dab5af/pypptx_with_oxml-1.0.3-py3-none-any.whl")
sha512sums=('0d56de50f3c4695c4086ff4e338458340ea2ba88e91d8ad17e728ab68c854339c7aeef2e1e1624aea2584bbce52583b2e1978a7b411e3bbd5fd3fe1942bfe096')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl "${_name}-${pkgver}.dist-info/licenses/LICENSE"
  )
}
