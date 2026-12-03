# Maintainer: lucas007 <lucaszhou007@163.com>

pkgname=python-mathml2omml
_name=mathml2omml
pkgver=0.0.2
pkgrel=1
pkgdesc='Convert MathML to Office MathML (OMML) for DOCX rendering'
arch=('any')
url='https://github.com/UserUtopia/mathml2omml'
license=('MIT')
depends=('python')
makedepends=('python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/b8/c9/0359d7975900d26e30c39d0058828cc1f787ae75171866112aa7e4ce4c76/mathml2omml-0.0.2-py3-none-any.whl")
sha512sums=('1e09d1b776276b8f2d04e4743789ba1539b58309d5271f3e52706fc2d2a4c19c3a49b97db0ee3bd07124d1e2b3100a18e90552fe7657d8c5d8a78b849cc8c2d4')

package() {
  python -m installer --destdir="$pkgdir" "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl
  install -Dm644 /dev/stdin "$pkgdir/usr/share/licenses/$pkgname/LICENSE" < <(
    bsdtar -xOf "$srcdir"/"${_name}-${pkgver}"-py3-none-any.whl "${_name}-${pkgver}.dist-info/LICENSE"
  )
}
